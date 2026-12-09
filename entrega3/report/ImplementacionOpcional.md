# Implementación opcional con IA

**Equipo:** Hienitas · **Entrega 3 (11/12/2026)** · Se presenta conforme a las condiciones del profesorado; no sustituye a ningún artefacto obligatorio.

## 1. Alcance

Se implementa un **prototipo vertical y acotado** de las partes del diseño donde el informe de revisión de la Entrega 2 pedía precisión y donde el comportamiento es comprobable con pruebas automáticas:

| Parte del diseño | Casos de uso / requisitos | Qué se implementa |
|---|---|---|
| Conciliación de cobros de pasarela (PD-05, DS-03) | UC-17; FR-067.1, FR-068; AD-09, AD-10 | Procesamiento idempotente y atómico de un evento de pago: UK `(fuente, eventoExternoId)`, transacción única cobro + versión de factura + auditoría, resultado `CONCILIADO`, `POR_CONCILIAR` o `YA_PROCESADO` |
| Cálculo de tarifa (PD-02) | UC-08, UC-14; FR-041, FR-042; A-16 | Strategy: estándar, prorrateo de alta (regla A-16 / RB-02 validada por el cliente), excepción comercial por decoración |
| Ciclo de vida de la factura (PD-01) | UC-12, UC-15, UC-16; A-14 | Transiciones válidas e inválidas entre estados de documento |
| Persistencia | Modelo físico de la Entrega 2 | Subconjunto de `CLIENTE`, `FACTURA`, `COBRO`, `AUDITORIA_LOG` con las mismas restricciones (UK, `version`, auditoría de solo inserción) |

**Exclusiones.** No hay interfaz gráfica, API HTTP, autenticación ni Proxy (PD-10), no hay Command (PD-09), PDF, envío de correo, planificador ni workers; los resultados de rendimiento no se miden. No se implementa el cierre de periodo (RB-08) en la conciliación. Stripe no se simula con un adaptador: el servicio recibe directamente un `EventoPago` ya traducido.

## 2. Código e instrucciones de ejecución

Código en [`implementacion/`](../implementacion/) (misma estructura que el repositorio https://github.com/pablorv3/Hienitas-ADAP).

```
implementacion/
  turbine/db.py            esquema SQLite (subconjunto del ER de la Entrega 2)
  turbine/tarifas.py       Strategy de cálculo de tarifa
  turbine/estados.py       State de la factura
  turbine/conciliacion.py  servicio de conciliación idempotente y atómico
  tests/                   19 pruebas
  demo.py                  demostración
  requirements.txt         solo pytest
```

Requisitos: Python 3.11 o superior (probado con 3.13). Dependencias: ninguna salvo `pytest` para las pruebas; no hay secretos ni configuración.

```
cd implementacion
pip install -r requirements.txt      # solo para las pruebas
python3 demo.py                      # demostración
python3 -m pytest -v                 # 19 pruebas
```

## 3. Uso de herramientas de IA

- **Herramienta:** Claude (Anthropic), con acceso a las Entregas 1 y 2, al informe de revisión y a un entorno de ejecución.
- **Tareas delegadas en la IA:** redacción del código y de las pruebas, y de este documento, a partir del diseño existente (ER, clases, DS-03, requisitos).
- **Decisiones tomadas a partir del diseño, no de la IA:** nombres de tablas y columnas, restricciones, reglas A-14 y A-16, patrones; la IA no ha añadido funcionalidad nueva al diseño.
- **Decisiones de implementación que introdujo la IA y que el equipo debe aprobar:** SQLite como motor de pruebas; saldo derivado (no columna); `POR_CONCILIAR` para facturas no emitidas, de otra moneda, desconocidas o con importe superior al saldo; usuario de auditoría «SISTEMA-PASARELA».
- **Revisión humana:** ⚠ CONFIRMAR por el equipo quién ha revisado el código, la fecha y el resultado de esa revisión. Hasta que conste, este informe no declara que haya habido revisión humana.

## 4. Coherencia y validación

Salida de las pruebas guardada en [`implementacion/salida_pruebas.txt`](../implementacion/salida_pruebas.txt) (19 aprobadas) y de la demostración en `implementacion/salida_demo.txt`.

| Caso de uso | Evidencia de ejecución o prueba | Resultado | Limitaciones |
|---|---|---|---|
| UC-17 Conciliar cobros | `test_concilia_y_deja_auditoria`, `test_pago_parcial_y_resto` | Cobro conciliado; saldo derivado y estado de cobro correctos; una auditoría por cobro | Solo un evento de un cobro por llamada |
| UC-17 (FR-067.1) evento duplicado | `test_evento_duplicado_responde_procesado_sin_duplicar`, `test_uk_en_bd_protege_aunque_falle_la_comprobacion_previa` | Segunda entrega → `YA_PROCESADO`; un único cobro y saldo sin doble descuento; la UK protege aunque la comprobación previa no vea el cobro | — |
| UC-17 fallo de escritura | `test_fallo_en_escritura_revierte_todo_y_reintento_funciona` | Con fallo simulado entre cobro y auditoría no queda cobro, ni auditoría, ni cambio de versión; el reintento concilia | El fallo se simula por inyección, no por caída real del disco |
| UC-17 concurrencia | `test_entregas_simultaneas_del_mismo_evento` (6 hilos, 6 conexiones) | 1 `CONCILIADO` y 5 `YA_PROCESADO`; un solo cobro | Probado solo con SQLite; el control de versión de la factura (AD-10) se incrementa pero no se prueba un editor concurrente |
| UC-17 (FR-068) importe distinto | `test_importe_superior_al_saldo_queda_por_conciliar`, `test_factura_desconocida_o_no_emitida_por_conciliar` | Quedan `POR_CONCILIAR`, sin cambiar saldo ni versión | Regla de importe inferior/superior simplificada; la resolución manual (UI-11) no está implementada |
| AD-09 auditoría | `test_auditoria_es_append_only` | UPDATE y DELETE en `AUDITORIA_LOG` rechazados por triggers | No se prueba la cadena de custodia ni los permisos de BD |
| UC-08, UC-14 / A-16 | `test_prorrateo_a16_caso_del_enunciado` y otras 4 en `test_tarifas.py` | 890 × 10 / 31 = 287,10 €; descuento del 10 % → 258,39 € | Regla A-16 / RB-02 validada oficialmente por el cliente (días naturales exactos, redondeo `HALF_UP` a 2 decimales); sin limitaciones adicionales de la regla |
| UC-12, UC-16 estados | `test_estados.py` (5 pruebas) | Transiciones válidas aceptadas; las inválidas lanzan `TransicionInvalida` | Solo seis estados de documento; el estado de cobro se deriva en `conciliacion.py` |

## 5. Desviaciones del diseño y limitaciones

- **Subconjunto del ER:** solo cuatro tablas, sin `SERIE`, `LINEA_FACTURA`, `USUARIO` ni claves foráneas de usuario; `AUDITORIA_LOG.usuarioId` guarda un texto, no una FK, porque no existe `USUARIO` en el prototipo. Los importes se guardan como texto (SQLite no tiene DECIMAL); en un motor relacional real serían `DECIMAL(12,2)` como en el ER.
- **Saldo derivado:** el ER no define una columna de saldo; se calcula, por lo que el «cambio de saldo» es el propio cobro conciliado. Coherente con A-14.
- **Adapter no implementado:** el servicio recibe un `EventoPago` ya traducido; PD-05 queda sin código.
- **Control de versión (AD-10):** `FACTURA.version` se incrementa al conciliar, pero con `BEGIN IMMEDIATE` los escritores se serializan; el conflicto de versión está previsto en el código y **no se ha probado**.
- **No cubierto:** periodos cerrados, reintento automático por un planificador, Proxy, Command, notificaciones (Observer), PDF, envío, API, interfaz. Ningún resultado de rendimiento ni de carga se afirma.
- **Para producción:** habría que repetir las pruebas de concurrencia en el motor definitivo y revisar el aislamiento transaccional de ese motor.
