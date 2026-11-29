# Instrumentos de evaluación

Instrumentos aplicados en la fase F1 (identificación de requisitos) y en la fase F7 (evaluación de usabilidad). Corresponden al Anexo D de la memoria. Las respuestas individuales no se publican, conforme al consentimiento de los participantes; los resultados agregados están en `resultados/evaluacion/`.

## 1. Cuestionario de necesidades de información (fase F1)

Aplicado en Microsoft Forms del 22 al 23 de octubre de 2026, de forma anónima (n = 7).

**Perfil:** rol principal; tipo de organización; años de experiencia en TI; herramienta de gestión de incidentes y solicitudes.

**Importancia.** «Para tomar decisiones en un área de seguridad, ¿qué tan importante es contar con la siguiente información?». Escala: nada importante (1), poco importante (2), moderadamente importante (3), muy importante (4), imprescindible (5).

| N.º | Necesidad | Indicador |
|---|---|---|
| 1 | Número total de casos (incidentes y solicitudes) que gestiona el área | I01 |
| 2 | Número de incidentes de seguridad y su evolución en el tiempo | I02 |
| 3 | Número de solicitudes de servicio (por ejemplo, gestión de accesos) | I03 |
| 4 | Número de casos pendientes de resolución | I04 |
| 5 | Número de incidentes de prioridad alta o superior | I05 |
| 6 | Tiempo medio de resolución de los casos, según su prioridad | I06 |
| 7 | Porcentaje de casos resueltos dentro del tiempo comprometido (SLA) | I07 |
| 8 | Número de vulnerabilidades detectadas en los escaneos | I08 |
| 9 | Número de vulnerabilidades sin corregir | I09 |
| 10 | Número de vulnerabilidades críticas sin corregir | I10 |
| 11 | Tiempo medio de corrección de las vulnerabilidades | I11 |
| 12 | Número de casos resueltos sin fecha de resolución | Q12 |
| 13 | Número de registros con fechas contradictorias (cierre antes de la apertura) | Q13 |
| 14 | Número de registros con prioridad vacía o inválida | Q14 |
| 15 | Número de hallazgos con una puntuación CVSS imposible | Q15 |
| 16 | Número de hallazgos cuya severidad no corresponde a su CVSS | Q16 |
| 17 | Tiempo medio de detección de los incidentes | No cubierta |
| 18 | Tipos de ataque o amenaza más frecuentes | No cubierta (parcial) |
| 19 | Porcentaje de equipos con los parches al día | No cubierta |
| 20 | Número de incidentes repetidos sobre un mismo activo | No cubierta |

**Criterios y umbrales:** asignación de la prioridad de los incidentes; clasificación de la severidad de las vulnerabilidades; cumplimiento mínimo aceptable del SLA; plazo de corrección de una vulnerabilidad crítica; problemas de calidad observados; filtros necesarios para investigar una alerta.

## 2. Guía de la entrevista complementaria (fase F1)

Entrevista semiestructurada, sin mostrar el tablero (participante E01).

1. ¿Qué decisiones sobre incidentes y vulnerabilidades necesita tomar habitualmente el equipo de seguridad?
2. ¿Qué fuentes de datos y campos deberían usarse para calcular los indicadores que apoyan esas decisiones?
3. ¿Qué criterios emplea la organización para clasificar la prioridad de los incidentes y la severidad de las vulnerabilidades?
4. ¿Qué umbrales utiliza o recomendaría para alertar sobre el incumplimiento del SLA o las vulnerabilidades críticas abiertas? ¿En qué política o referencia se basan?
5. ¿Qué problemas de calidad de datos podrían distorsionar la interpretación de los indicadores?
6. ¿Qué filtros, gráficos o detalles necesitaría para investigar una alerta?

## 3. Protocolo de la evaluación de usabilidad (fase F7)

Sesiones individuales remotas, sin grabación, el 28 y el 29 de octubre de 2026 (n = 5, códigos P01 a P05). El participante controla el tablero (escenario A, sin filtros) mediante la pantalla compartida.

**Texto leído antes de las tareas:** «En el tablero verá dos términos. SLA es el plazo máximo acordado para resolver un ticket; el cumplimiento del SLA es el porcentaje de tickets resueltos dentro de ese plazo. MTTR es el tiempo medio que se tarda en resolver un ticket».

**Tareas** (límite de 3 minutos cada una; se registran la respuesta, el tiempo y el éxito):

| Tarea | Pregunta | Respuesta esperada |
|---|---|---|
| T1 | ¿Cuántos tickets se registraron en 2025? | 1 176 |
| T2 | ¿Qué mes de 2025 tuvo el menor porcentaje de tickets resueltos dentro del plazo (cumplimiento del SLA)? | Agosto (78,6 %) |
| T3 | ¿Cuánto se tarda en promedio en resolver los tickets de prioridad Alta? | 15,1 h |
| T4 | ¿Qué área tiene más vulnerabilidades abiertas? | Talento Humano (15) |
| T5 | ¿Cuántas vulnerabilidades abiertas hay en activos expuestos a Internet? | 4 |
| T6 | ¿Cuántos tickets resueltos no tienen fecha de resolución y qué técnico concentra más casos? | 15; Analista 05 (6) |

**Cuestionario SUS** (traducción propia de Brooke, 1996; de «totalmente en desacuerdo» a «totalmente de acuerdo»):

1. Creo que me gustaría usar este tablero con frecuencia.
2. El tablero me pareció innecesariamente complejo.
3. El tablero me pareció fácil de usar.
4. Creo que necesitaría la ayuda de una persona con conocimientos técnicos para usar este tablero.
5. Las funciones del tablero están bien integradas.
6. El tablero me pareció demasiado inconsistente.
7. Imagino que la mayoría de las personas aprendería a usar este tablero muy rápidamente.
8. El tablero me pareció muy difícil de usar.
9. Me sentí muy seguro al usar el tablero.
10. Necesité aprender muchas cosas antes de poder usar este tablero.

**Preguntas abiertas:**

1. ¿Qué indicadores del tablero considera más útiles para las decisiones de un área de seguridad y por qué?
2. ¿Se entienden con claridad los indicadores de tiempo de resolución y de cumplimiento de plazos (SLA)? ¿Cómo los mediría o nombraría usted?
3. ¿La información de calidad de datos del tablero le ayudaría a valorar la fiabilidad de los resultados?
4. ¿Qué limitaciones observa al evaluar un tablero construido con datos simulados?
