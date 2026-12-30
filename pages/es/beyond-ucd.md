# Más allá del UCD: marcos y enfoques de diseño para la Web3

[El estado de la cuestión](lay-of-the-land.md) cubrió lo básico: el diseño centrado en el usuario (UCD), las heurísticas de usabilidad de Nielsen, las heurísticas de ethereum.org para la Web3, los patrones de autocustodia de la Bitcoin Design Guide y las muchas formas de conectar apps y carteras. Este artículo va un paso más allá. El UCD pregunta si una pantalla es usable. Los marcos siguientes preguntan si estamos construyendo el producto adecuado, si se mantiene coherente entre carteras, cadenas, personas y años, y si sigue siendo seguro cuando alguien intenta engañar al usuario.

Investigamos esto en directo en la [call n.º 20](/calls ':ignore') (2026/12/16), con un asistente de IA como punto de partida, y después comprobamos y reescribimos los resultados. Cada entrada tiene una definición corta, por qué importa en la Web3, un ejemplo de Cardano cuando encontramos uno, y dónde leer más. Cada una lleva además una etiqueta:

- **Establecido**: práctica bien conocida, con mucho trabajo detrás.
- **Emergente**: gana terreno, pero los patrones y las herramientas aún se están asentando.
- **Riesgo de hype**: merece la pena seguirlo, pero las promesas van por delante de lo que se ha entregado.

?> Esto es un mapa, no un temario. Elige la entrada que encaje con el problema que tienes delante y ven a una [call](join-calls.md) a decirnos qué falta.

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="Más allá del UCD: un recorrido rápido por las nueve secciones" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>Proceso y estrategia</li>
<li data-t="38.04"><span class="n">2</span>Comportamiento y cognición</li>
<li data-t="52.57"><span class="n">3</span>Accesibilidad e inclusión</li>
<li data-t="70.10"><span class="n">4</span>Diseño de contenido y escritura UX</li>
<li data-t="86.22"><span class="n">5</span>Ética y seguridad</li>
<li data-t="99.24"><span class="n">6</span>Design systems y operaciones</li>
<li data-t="111.48"><span class="n">7</span>Investigación en comunidades</li>
<li data-t="127.60"><span class="n">8</span>Cambios nativos de la Web3</li>
<li data-t="138.56"><span class="n">9</span>Diseño en la era de la IA</li>
</ol>
</div>

## 1. Proceso y estrategia: antes de la pantalla :id=_1-process-and-strategy-before-the-screen

El UCD da por hecho que ya sabes qué construir. Estos marcos trabajan antes: deciden qué merece la pena construir y lo conectan con todo lo que lo rodea.

### Double Diamond (doble diamante) · Establecido :id=double-diamond-·-established

**Qué es:** dos rondas de abrir y acotar. Primero explora el problema en toda su amplitud y quédate con el correcto. Después explora soluciones en amplitud y decide qué entregar.

**Por qué la Web3 lo necesita:** los equipos de Web3 suelen saltarse el primer diamante. Parten de una pieza técnica ("una Hydra head", "un smart contract") y le encajan una interfaz, sin preguntar antes qué problema humano resuelve.

**Ejemplo:** antes de diseñar un juego de cartas online en Hydra, pregunta por qué los jugadores desconfían de las plataformas online: barajas amañadas, connivencia, retiradas congeladas. Solo entonces decide que la respuesta son repartos verificables y un juego rápido off-chain.

**Leer:** Design Council, *Framework for Innovation* (el Double Diamond); Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch* (el Double Diamond "renovado").

### Jobs-to-be-Done y Outcome-Driven Innovation · Establecido :id=jobs-to-be-done-and-outcome-driven-innovation-·-established

**Qué es:** la gente no compra funciones ni tokens. "Contrata" un producto para avanzar en una situación concreta, y puedes medir lo bien que lo hace frente a los resultados que busca.

**Por qué la Web3 lo necesita:** atraviesa el sesgo de los nativos de cripto. Nadie quiere "herencia descentralizada". Quieren que su familia pueda pagar la hipoteca sin un largo proceso legal.

**Ejemplo:** antes de que una cartera añada otra función más, entrevista a personas que hayan cambiado de cartera hace poco y pregunta qué les hizo dejar la antigua y para qué "contrataron" la nueva.

**Leer:** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX y Continuous Discovery · Establecido :id=lean-ux-and-continuous-discovery-·-established

**Qué es:** en lugar de escribir especificaciones detalladas por adelantado, haz ciclos cortos de hipótesis, experimento y aprendizaje, con contacto regular con los usuarios y una lista explícita de supuestos arriesgados.

**Por qué la Web3 lo necesita:** los smart contracts son caros de auditar y difíciles de cambiar una vez desplegados. Probar una idea con un prototipo interactivo antes de escribir validadores en Aiken o Plutus puede ahorrar meses.

**Ejemplo:** antes de construir un contrato de reparto de royalties para una app de música, prueba con una "puerta falsa" (un botón que lleva a una página de "próximamente") si los oyentes siquiera notan, o les importa, que a los artistas se les paga on-chain.

**Leer:** Jeff Gothelf y Josh Seiden, *Lean UX*; Teresa Torres, *Continuous Discovery Habits*.

### Diseño de servicios y blueprints · Establecido :id=service-design-and-blueprinting-·-established

**Qué es:** mapear todo el recorrido del usuario a lo largo del tiempo, junto con todo lo que ocurre entre bastidores: otras personas, smart contracts, indexadores, servicios off-chain y hechos del mundo real.

**Por qué la Web3 lo necesita:** los productos Web3 fallan en las costuras entre app, cartera, layer 2, entrada desde dinero fiat y el mundo legal o físico. Ninguna pantalla por sí sola muestra esas costuras.

**Ejemplo:** cualquier producto cuyo recorrido abarque años o varias personas. Un producto de herencia o de ahorro a largo plazo va desde la configuración, pasando por años de inactividad, hasta un certificado de defunción, las reclamaciones de los herederos y la recuperación de una cartera. Un juego en Hydra va de una entrada on-chain, pasando por el juego off-chain, hasta la liquidación, y tiene que volver a funcionar cuando alguien se desconecta a mitad.

**Leer:** Andy Polaine, Lavrans Løvlie y Ben Reason, *Service Design: From Insight to Implementation*.

### Cuál elegir :id=which-one-to-reach-for

| Marco | Supera a los demás cuando… |
|---|---|
| Double Diamond | El equipo está anclado en una función técnica y necesita replantear el problema del usuario |
| JTBD / ODI | Entras en un mercado tradicional (música, ahorro, planificación de herencias) y compites con hábitos de la Web2 u offline |
| Lean UX | El tiempo de ingeniería es escaso y hay supuestos arriesgados que probar antes de escribir contratos |
| Diseño de servicios | La experiencia abarca varios canales, personas, plazos largos o traspasos al mundo real |

## 2. Comportamiento y cognición: cómo decide la gente en realidad :id=_2-behavior-and-cognition-how-people-actually-decide

### Modelos mentales · Establecido :id=mental-models-·-established

**Qué es:** la gente predice cómo funciona un sistema a partir de metáforas que ya conoce (una cuenta bancaria, el efectivo en la cartera, una pila de fichas), no a partir de cómo están estructurados realmente sus datos.

**Por qué la Web3 lo necesita:** el modelo eUTxO de Cardano tiene una cantidad mínima de ADA bloqueada junto a los tokens, colateral y UTxO que solo se pueden gastar una vez. Choca con el modelo de "saldo de cuenta" que la gente trae de la banca y de las cadenas basadas en cuentas. Cuando la interfaz deja ver esa fontanería, los usuarios dejan de confiar en lo que ven.

**Ejemplo:** un usuario con 100 ADA y algunos tokens no puede enviar los 100 ADA, porque una parte tiene que quedarse con los tokens. La interfaz debería explicarlo como "ADA que se queda con tus tokens", no mostrar un error sobre valores mínimos de UTxO.

**Leer:** Don Norman, *The Design of Everyday Things* (capítulos 1 y 2); Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/); Mai et al., *User Mental Models of Cryptocurrency Systems* (SOUPS 2020).

### Carga cognitiva · Establecido :id=cognitive-load-·-established

**Qué es:** la memoria de trabajo es pequeña. El buen diseño elimina el esfuerzo que viene de la propia interfaz, para que la gente dedique su atención a la decisión que de verdad importa.

**Por qué la Web3 lo necesita:** a quien gasta toda su atención en descifrar hashes, cantidades en lovelace y direcciones de scripts no le queda ninguna para notar que la transacción hace algo que no pretendía.

**Ejemplo:** dividir la configuración de un contrato complejo en pasos de una sola decisión, en lugar de una pantalla con épocas, direcciones de scripts y campos de datum.

**Leer:** el trabajo de John Sweller sobre la teoría de la carga cognitiva; Jon Yablonski, [*Laws of UX*](https://lawsofux.com/) (la ley de Miller, la ley de Hick y otras).

### Diseño conductual y fricción · Establecido :id=behavioral-design-and-friction-·-established

**Qué es:** ajustar la fricción a propósito. Quitarla de las acciones seguras y rutinarias, y poner "badenes" deliberados antes de las irreversibles y de alto riesgo.

**Por qué la Web3 lo necesita:** la Web2 lo optimiza todo para un solo clic. Con autocustodia, firmar sin esfuerzo es un peligro. La fricción en el lugar adecuado evita desastres.

**Ejemplo:** las jugadas dentro de una Hydra head pueden ser instantáneas y no necesitar ventanas emergentes de la cartera. Cambiar quién hereda una cartera, o enviar una cantidad grande a una dirección nueva, merece una pantalla de revisión, una pausa o un periodo de reflexión.

**Leer:** Daniel Kahneman, *Thinking, Fast and Slow* (pensamiento rápido y lento); BJ Fogg, *Tiny Habits* (el Fogg Behavior Model).

### Calibración de la confianza · Emergente en la Web3 :id=trust-calibration-·-emerging-in-web3

**Qué es:** diseñar señales para que la gente ni confíe a ciegas en una app maliciosa ni abandone una legítima por miedo.

**Por qué la Web3 lo necesita:** los protocolos "trustless" siguen pidiendo a la gente que confíe en un frontend, una auditoría y una vía de recuperación. Tanto el exceso como la falta de confianza son fallos.

**Ejemplo:** un juego que usa aleatoriedad verificable puede mostrar un sencillo recibo de "verifica esta mano" que cualquiera puede comprobar, en lugar de pedir a los jugadores que crean en la limpieza del juego o lean un artículo de criptografía.

**Leer:** Rachel Botsman, *Who Can You Trust?*; investigación en seguridad usable sobre cómo entiende la gente las criptomonedas (artículos de SOUPS y CHI).

## 3. Accesibilidad e inclusión :id=_3-accessibility-and-inclusion

### WCAG 2.2 y accesibilidad cognitiva · Establecido :id=wcag-22-and-cognitive-accessibility-·-established

**Qué es:** hacer interfaces perceptibles, operables, comprensibles y robustas para personas con discapacidad visual, motora, auditiva o cognitiva.

**Por qué la Web3 lo necesita:** copiar una seed phrase, comparar diferencias minúsculas entre direcciones, ventanas de la cartera que caducan y estados que solo se indican con color incumplen la accesibilidad básica. Dejan fuera a las personas mayores, que a menudo son justo quienes tienen ahorros que proteger.

**Ejemplo:** letra de alto contraste, tiempos de espera generosos en las conexiones con la cartera, resúmenes de transacciones que un lector de pantalla pueda leer y kits de recuperación que se puedan imprimir.

**Leer:** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### Poco ancho de banda, offline-first y dispositivos modestos · Establecido :id=low-bandwidth-offline-first-and-low-end-devices-·-established

**Qué es:** diseñar para conexiones inestables, datos móviles caros y teléfonos Android de gama de entrada.

**Por qué la Web3 lo necesita:** Cardano tiene comunidades de base fuertes en África, América Latina y el Sudeste Asiático, donde los paquetes pesados de JavaScript, las consultas constantes al servidor y los contenidos en alta resolución no funcionan.

**Ejemplo:** una app de contenidos que adapta la calidad del audio a la conexión, guarda metadatos en caché y mantiene ligeros los pasos de la cartera, para que quien escucha con una conexión 3G lenta no se quede fuera.

**Leer:** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) y las guías de Core Web Vitals; el Inclusive Design Research Centre.

### Lenguaje sencillo, localización y encaje cultural · Establecido :id=plain-language-localization-and-cultural-fit-·-established

**Qué es:** adaptar las interfaces a otros idiomas, escrituras, diseños de derecha a izquierda y hábitos locales con el dinero, en lugar de traducir a máquina la jerga cripto inglesa.

**Por qué la Web3 lo necesita:** palabras como "stake", "burn", "epoch" o "gas" o no se traducen, o adquieren significados literales alarmantes en otros idiomas.

**Ejemplo:** dar propina, ser mecenas y comprar son actos sociales distintos en culturas distintas. Una función de apoyo a creadores debería usar la que resulte natural en cada mercado.

**Leer:** W3C, buenas prácticas de *Internationalization*; Sasha Costanza-Chock, *Design Justice*, y los [principios de la Design Justice Network](https://designjustice.org/read-the-principles).

## 4. Diseño de contenido y escritura UX :id=_4-content-design-and-ux-writing

### El diseño de contenido como capa de seguridad · Establecido :id=content-design-as-a-safety-layer-·-established

**Qué es:** estructurar la información y escribir el texto de la interfaz para que la gente entienda qué va a pasar antes de actuar.

**Por qué la Web3 lo necesita:** mucho de lo que falla en la UX de la Web3 es un problema de lenguaje. Las interfaces muestran el interior del registro (datum, redeemer, CBOR, lovelace) en lugar de lo que el usuario intenta hacer y lo que va a pasar.

**Ejemplo:** "Firmar transacción para actualizar el inline datum" pasa a ser "Confirma a Alice como tu beneficiaria: recibe el 50 % tras 12 meses de inactividad".

**Leer:** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### Un solo vocabulario, en todas partes · Establecido :id=one-vocabulary-everywhere-·-established

**Qué es:** mantener un glosario común en la app, los avisos de la cartera, la documentación y los mensajes de error, para que lo mismo nunca tenga tres nombres.

**Por qué la Web3 lo necesita:** cuando la app dice "Depositar", la cartera dice "Bloquear en script" y el explorador dice "Llamada a contrato", la gente entra en pánico y abandona.

**Ejemplo:** una app en Hydra elige "Unirse", "Tu saldo en esta mesa" y "Retirar", y los usa en la app, en la documentación y en sus publicaciones, nunca "Commit UTxO" ni "Fanout".

**Leer:** Carrie Hane y Mike Atherton, *Designing Connected Content*; guías de estilo públicas como la [de GOV.UK](https://www.gov.uk/guidance/style-guide) y Shopify Polaris.

## 5. Ética y seguridad :id=_5-ethics-and-safety

### Auditorías de diseño engañoso · Establecido :id=deceptive-design-audits-·-established

**Qué es:** encontrar y eliminar trucos de interfaz que empujan a la gente a compromisos financieros, dependencia o pérdidas de privacidad que no pretendía.

**Por qué la Web3 lo necesita:** los incentivos de los tokens tientan a los equipos con cuentas atrás, tarifas y slippage ocultos, bloqueos premarcados y mecánicas de FOMO. En Europa, el Reglamento de Servicios Digitales también restringe las interfaces engañosas en las plataformas online (artículo 25).

**Ejemplo:** una auditoría de un juego o una app de trading que comprueba que las tarifas se muestran por adelantado, que las probabilidades son claras y que nada incita a una "recompra" justo después de una pérdida.

**Leer:** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### Vista previa de transacciones y firma legible · Emergente, en camino de ser estándar :id=transaction-previews-and-readable-signing-·-emerging-becoming-standard

**Qué es:** mostrar el cambio exacto en saldos y permisos antes de firmar nada.

**Por qué la Web3 lo necesita:** se pide a la gente que firme datos de transacción en bruto que no puede leer, y la "firma a ciegas" es una de las principales vías de los wallet drainers. Varias carteras EVM ya simulan la transacción antes de firmar. En Cardano, las carteras muestran entradas y salidas, pero lo legible que resulta varía mucho.

**Ejemplo:** una vista previa que dice "Envías 50 ADA · Recibes 50 fichas de la mesa · Nada más sale de tu cartera". También puede viajar con la transacción un mensaje corto y legible, como metadatos, según la [CIP-20](https://cips.cardano.org/cip/CIP-0020) (etiqueta de metadatos 674), que muchas carteras y exploradores muestran.

**Leer:** las funciones de simulación de transacciones de carteras como Rabby; la especificación CIP-20.

### Diseñar contra atacantes · Emergente :id=designing-against-attackers-·-emerging

**Qué es:** diseñar dando por hecho que los atacantes clonarán tu frontend, imitarán tu dominio o sustituirán una dirección copiada en el portapapeles.

**Por qué la Web3 lo necesita:** un frontend comprometido puede vaciar carteras aunque el smart contract no tenga fallos.

**Ejemplo:** nombres verificados y libretas de direcciones para creadores, para que los fans nunca den propina a una cuenta parecida; mostrar los primeros y los últimos caracteres de cada dirección, con un aviso claro cuando una dirección es nueva para el usuario.

**Leer:** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. Design systems y design ops para equipos pequeños :id=_6-design-systems-and-design-ops-for-small-teams

### Design tokens · Establecido :id=design-tokens-·-established

**Qué es:** guardar colores, espaciados, tipografía y radios de las esquinas como variables, escritas una vez y usadas en CSS, apps móviles y herramientas de diseño por igual.

**Por qué la Web3 lo necesita:** los equipos pequeños lanzan a la vez una app web, una app móvil complementaria y widgets para incrustar, y no les sobran horas para mantener los estilos sincronizados a mano.

**Ejemplo:** un kit compartido de componentes propios de Cardano (un botón de conexión, una píldora de dirección, un formateador de cantidades de ADA y tokens, un aviso de estado de la transacción) que cada proyecto adapta a su marca.

**Leer:** el W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/); los textos de Nathan Curtis sobre design systems (EightShapes).

### Design ops ligero para equipos open source · Establecido :id=lean-design-ops-for-open-source-teams-·-established

**Qué es:** hábitos ligeros que permiten a uno o dos diseñadores apoyar a varios equipos formados sobre todo por ingenieros: plantillas de issues compartidas, críticas asíncronas grabadas, una biblioteca de componentes viva.

**Por qué la Web3 lo necesita:** los equipos incipientes de Cardano son sobre todo desarrolladores que trabajan de forma asíncrona en Discord y GitHub. Los archivos de diseño que nadie mantiene se quedan obsoletos enseguida.

**Ejemplo:** una plantilla de issue de "revisión de diseño" en GitHub, demostraciones cortas grabadas en lugar de reuniones, y componentes documentados en una herramienta como Storybook junto al código.

**Leer:** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> Herramientas gratuitas y open source como [Penpot](https://penpot.app/) admiten design tokens y componentes y puedes alojarlas tú mismo (ver [El estado de la cuestión](lay-of-the-land.md)).

## 7. Investigación en comunidades seudónimas y descentralizadas :id=_7-research-in-pseudonymous-and-decentralized-communities

### Pruebas remotas no moderadas · Establecido :id=unmoderated-remote-testing-·-established

**Qué es:** la gente completa tareas en un prototipo o una versión en testnet a su propio ritmo, grabando pantalla y voz, sin tener que revelar quién es.

**Por qué la Web3 lo necesita:** muchos usuarios de cripto valoran su seudonimia y viven en husos horarios distintos. Insistir en videollamadas programadas con la cámara encendida sesga quién participa.

**Ejemplo:** probar la entrada de nuevos usuarios en la testnet preprod de Cardano con un grupo de miembros seudónimos de la comunidad, cada uno con una cartera de prueba ya con fondos.

**Leer:** Erika Hall, *Just Enough Research*; las guías del Nielsen Norman Group sobre pruebas de usabilidad remotas.

### Datos on-chain como investigación del comportamiento · Emergente en UX :id=on-chain-data-as-behavioral-research-·-emerging-in-ux

**Qué es:** combinar lo que muestra el registro público (dónde abandona la gente, transacciones fallidas, uso repetido) con entrevistas, para comparar lo que la gente hace con lo que dice.

**Por qué la Web3 lo necesita:** la analítica de la Web2 se detiene en la frontera de la cartera y a menudo la bloquean las herramientas de privacidad. El registro, en cambio, recoge comportamiento real en público.

**Ejemplo:** usar un indexador como Koios para ver cuántas personas completan el paso 1 de la configuración de un contrato pero nunca el paso 2, y luego entrevistar a algunas para saber por qué.

**Leer:** Sam Ladner, *Mixed Methods*.

!> Los datos on-chain son públicos, pero siguen siendo personales. Agrégalos, no señales a nadie en particular y di cuándo los usas.

### Codiseño liderado por la comunidad y atento a la gobernanza · Emergente :id=community-led-and-governance-aware-co-design-·-emerging

**Qué es:** integrar el feedback y las prioridades de diseño en calls abiertas de la comunidad y en la gobernanza on-chain, en lugar de dejarlos en manos de un solo product manager.

**Por qué la Web3 lo necesita:** desde que el hard fork Plomin (enero de 2025) completó la gobernanza de la CIP-1694, muchas herramientas de Cardano responden ante los DReps, el tesoro y su comunidad, no ante una sola empresa.

**Ejemplo:** calls abiertas que aplican una tabla heurística común a apps reales de Cardano y publican los resultados, para que los equipos puedan citarlos en propuestas a Catalyst o al tesoro.

**Leer:** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. Cambios nativos de la Web3 en los últimos años, y dónde está Cardano :id=_8-web3-native-shifts-of-the-last-few-years-and-where-cardano-stands

### Passkeys y entrada sin seed phrase · Emergente, en rápida adopción :id=passkeys-and-seedless-onboarding-·-emerging-adopting-fast

**Qué es:** usar la biometría o el PIN del propio dispositivo (Face ID, huella dactilar, Windows Hello), mediante el estándar WebAuthn, para desbloquear o firmar, en lugar de anotar 24 palabras el primer día.

**Por qué la Web3 lo necesita:** elimina el mayor precipicio de la entrada, la ansiedad por la seed phrase, y las passkeys resisten el phishing porque están ligadas al dominio del sitio.

**En Cardano:** hoy, las passkeys sobre todo protegen una clave guardada en el dispositivo, o desbloquean una cartera integrada. Verificar la firma de una passkey directamente en un smart contract exigiría que la curva correspondiente (P-256) estuviera disponible on-chain, así que comprueba el estado actual de las funciones integradas de Plutus antes de diseñar contando con ello.

**Leer:** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/); las orientaciones de la FIDO Alliance sobre passkeys.

### Abstracción de cuentas y carteras programables · Establecido en cadenas EVM, distinto en Cardano :id=account-abstraction-and-programmable-wallets-·-established-on-evm-chains-different-on-cardano

**Qué es:** sustituir una clave única por una cartera con reglas programables: claves de sesión, límites de gasto, recuperación social, acciones por lotes.

**Por qué la Web3 lo necesita:** la gente puede jugar sin firmar cada jugada, o recuperar una cuenta sin un único punto de fallo.

**En Cardano:** no hay un modelo de cuentas que abstraer, así que las mismas ideas se construyen de otra forma. Los scripts nativos dan multisig y bloqueos temporales, los validadores en Plutus y Aiken pueden imponer reglas de gasto, y las CIP de conexión con carteras, como la [CIP-103](https://cips.cardano.org/cip/CIP-0103) (firma por lotes) y la [CIP-106](https://cips.cardano.org/cip/CIP-0106) (multisig), amplían lo que las apps pueden pedir a una cartera. Las "Babel fees", que permitirían pagar tarifas con tokens distintos del ADA, se han propuesto pero no están activas.

**Leer:** la especificación ERC-4337 de Ethereum, para el lado EVM; las CIP de Cardano de arriba.

### Intents y abstracción de cadenas · Emergente, riesgo de hype :id=intents-and-chain-abstraction-·-emerging-hype-risk

**Qué es:** el usuario declara el resultado que quiere ("cambiar 100 tokens por ADA", "unirme a esta mesa"), y otro software resuelve la ruta, los puentes y qué UTxO usar.

**Por qué la Web3 lo necesita:** oculta la fontanería de varios pasos, los movimientos entre capas y la contención que surge cuando mucha gente intenta gastar el mismo UTxO.

**En Cardano:** el modelo eUTxO ya describe las transacciones por sus salidas, y varios DEX de Cardano usan desde hace tiempo "batchers" de órdenes: el usuario coloca una orden y un batcher la ejecuta. Hydra saca las interacciones rápidas de la cadena principal con el mismo espíritu.

!> La "abstracción de cadenas" puede ocultar solvers centralizados, custodia o riesgo en los puentes. Abstraer los pasos está bien. Ocultar quién tiene los fondos no, y la interfaz sigue teniendo que revelarlo.

**Leer:** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. Diseño en la era de la IA :id=_9-design-in-the-ai-era

### Investigación y prototipado con ayuda de la IA · Práctica establecida :id=ai-assisted-research-and-prototyping-·-established-practice

**Qué es:** usar modelos de lenguaje para resumir entrevistas, agrupar los hallazgos de una revisión heurística, poner a prueba textos de interfaz y construir prototipos funcionales en horas.

**Por qué la Web3 lo necesita:** un equipo pequeño puede comparar tres versiones de una pantalla de transacción fallida, o de un flujo de emparejamiento con la cartera, en una sola tarde.

**Ejemplo:** este artículo, que empezó como una búsqueda con ayuda de la IA en una call en directo y después fue comprobado, corregido y reescrito por personas.

**Leer:** los artículos del Nielsen Norman Group sobre la IA en el trabajo de UX.

### UI generativa · Emergente, riesgo de hype :id=generative-ui-·-emerging-hype-risk

**Qué es:** interfaces que una IA monta al momento para el objetivo del usuario, en lugar de pantallas fijas.

**Por qué la Web3 lo necesita:** un usuario podría escribir "reparte mis ahorros 60/40 entre mis hijos a partir de 2030" y recibir una tarjeta de confirmación a medida. Eso solo funciona si unas reglas estrictas impiden que la IA se invente una dirección o un número.

**Ejemplo:** un asistente redacta la regla en lenguaje sencillo. Una pantalla fija y probada, no la IA, muestra exactamente lo que se va a firmar.

**Leer:** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### Lo que aún necesita a un humano · Establecido :id=what-still-needs-a-human-·-established

Calibrar la confianza, fijar límites éticos, asumir la responsabilidad de pérdidas irreversibles y tener empatía con usuarios vulnerables. Una IA puede producir una pantalla de firma convincente, pero no puede rendir cuentas cuando alguien pierde sus ahorros, y los atacantes usan las mismas herramientas para hacer páginas de phishing convincentes. Nada que mueva valor o cambie la custodia debería apoyarse solo en una interfaz generada: necesita comprobaciones deterministas, fricción deliberada y pruebas con personas reales.

## Hacia dónde vamos :id=where-we-go-next

De todo lo anterior, tres direcciones son las que más compensan ahora mismo a quienes construyen en Cardano:

1. **Diseño de contenido y modelos mentales para eUTxO e Hydra** (secciones 2 y 4). La mayoría de las apps de Cardano tropiezan con lo mismo: convertir la realidad del registro (UTxO, ADA mínimo, colateral, el ciclo de vida de una Hydra head) en un lenguaje que la gente ya entiende. No requiere cambios en los contratos y mejora todas las pantallas.
2. **Blueprints de servicio para flujos con varias personas o plazos largos** (sección 1). Muchos de los problemas más difíciles ocurren entre pantallas: a lo largo de días o años, entre la cartera y la app, entre la cadena y el mundo real. Un blueprint muestra esos puntos de fallo antes de que queden construidos.
3. **UX de seguridad y entrada sin seed phrase** (secciones 5 y 8). Las vistas previas legibles de transacciones y la entrada con passkeys son la forma en que la autocustodia llega a personas que nunca anotarán 24 palabras.

Estos son los candidatos para nuestras próximas [calls](join-calls.md) y artículos. Si construyes en Cardano y uno de ellos es tu problema de hoy, [ven a contárnoslo](https://45b.io/#links).

?> **Siguiente:** [Productos vs. apps](products-vs-apps.md), qué mantiene un producto en marcha una vez gastada la primera subvención.
