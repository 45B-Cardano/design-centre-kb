# Productos que duran: diseñar para la sostenibilidad

[Productos vs. apps](products-vs-apps.md) enumeró los modelos de negocio que pueden mantener vivo un proyecto de Cardano. Este artículo te ayuda a elegir uno, probarlo e integrarlo en el diseño del producto. Lo recorre una pregunta: **¿quién paga, por qué, y alcanza para seguir?**

<div class="hvideo">
<iframe src="/explainers/products-that-last/" title="Productos que duran: un recorrido rápido por las nueve secciones" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="121.38">
<li data-t="15.79"><span class="n">1</span>Los buenos productos también cierran</li>
<li data-t="31.43"><span class="n">2</span>Qué significa sostenible</li>
<li data-t="43.17"><span class="n">3</span>Quién paga, y por qué</li>
<li data-t="57.24"><span class="n">4</span>Cuatro formas de llegar</li>
<li data-t="69.14"><span class="n">5</span>Sigue una tarifa</li>
<li data-t="79.73"><span class="n">6</span>Diseña la petición</li>
<li data-t="91.13"><span class="n">7</span>Prueba antes de construir</li>
<li data-t="101.62"><span class="n">8</span>No es solo dinero</li>
<li data-t="111.40"><span class="n">9</span>Tu plan de una página</li>
</ol>
</div>

## De dónde viene este artículo :id=where-this-article-comes-from

En la [call n.º 18](/calls/design-call-18-2026-12-11 ':ignore') (2026/12/11) preguntamos a varios equipos cómo puede sostenerse un proyecto. Cada uno trajo una respuesta distinta de su propia experiencia:

- **Ken-Erik**, un CTO que ha llevado varias apps de la idea a la financiación: encuentra ingresos antes de escribir código.
- **Nat, de AdaLink**: construye primero lo que pueda generar ingresos antes, y deja que pague el siguiente paso.
- **Adriano, de GameChanger**: comparte una pequeña tarifa con todos los que hacen posible la transacción.
- **Newman, de Gimbalabs**: anota lo que cuesta, incluido tu propio tiempo, y luego construye un negocio alrededor del producto.
- **Niels**: las transacciones son solo los raíles. ¿Cuál es el tren, y qué valor lleva a la gente?
- **Lucas, de 45B**: diseña el flujo de dinero en el producto desde el principio, y deja espacio para que la gente pague lo que le parezca justo.

La conversación había empezado en la [call n.º 17](/calls/design-call-17-2026-12-09 ':ignore') y siguió en la [n.º 20](/calls/design-call-20-2026-12-16 ':ignore'), la [n.º 21](/calls/design-call-21-2026-12-18 ':ignore') y la [n.º 23](/calls/design-call-23-2026-12-23 ':ignore'). Después investigamos el tema más a fondo. Las fuentes están enlazadas donde las usamos.

## 1. Los buenos productos también cierran :id=_1-good-products-still-close

En 2026, productos conocidos de Cardano chocaron con el mismo muro. Estas son las razones que dieron ellos mismos:

- **TapTools**, una plataforma de análisis, [anunció en junio](https://crypto.news/cardano-analytics-platform-taptools-to-shut-down-after-4-years/) que cesaba su actividad de forma gradual tras la quinta salida de un alto cargo en el año. "Los costes de infraestructura son reales. Los costes de desarrollo son reales. Los costes de soporte son reales."
- **Blockfrost**, una API sobre la que están construidas muchas apps de Cardano, [cierra su servicio en mainnet el 2027/1/31](https://crypto.news/blockfrost-cardano-mainnet-api-shutdown/). Había pedido al tesoro unos 9,8 millones de ADA para pasar a manos de la comunidad, y la propuesta expiró sin votos suficientes.
- **Eternl**, una cartera, [dijo en diciembre](https://x.com/eternlwallet/status/2132380943549661566) que su camino previsto hacia la sostenibilidad no había funcionado. Va a abrir sus funciones Pro a todo el mundo y planea en su lugar una pequeña tarifa de servicio por transacción.

Ninguno dio como razón la falta de usuarios. La gente puede depender de un producto sin que nada en él convierta eso en ingresos.

Esto no es solo un problema de Cardano. En la encuesta de 2024 de Tidelift, el [60 % de los mantenedores de open source](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) dijo que no cobra por su trabajo.

## 2. ¿Qué significa "sostenible" para ti? :id=_2-what-does-quotsustainablequot-mean-for-you

No todos los proyectos tienen que convertirse en una empresa. En la call n.º 20, Newman describió la "prueba del lápiz" que usaba su abuelo: anota lo que gastas y luego lo que ganas. Después añadió la línea que casi todo el mundo se deja: **tu propio tiempo**. Eso da cuatro lugares en los que puede estar un proyecto:

| Nivel | Qué significa | Basta cuando… |
|---|---|---|
| **Afición** | Pagas tú las facturas | Te lleva unas pocas horas a la semana y lo disfrutas |
| **Punto de equilibrio** | Los ingresos cubren las facturas, no tu tiempo | Tienes otros ingresos, o es pronto todavía |
| **Sostenible** | Los ingresos cubren las facturas y el tiempo de todos | Hay gente que depende del producto |
| **Próspero** | Queda dinero para ahorrar, mejorar y crecer | Quieres escalar, o sobrevivir a un mal año |

<div class="vscroll">
<video controls preload="metadata" playsinline poster="/explainers/pencil-test.jpg" src="/explainers/pencil-test.mp4"></video>
<ol class="vscroll-cards">
<li data-t="0.00"><img src="img/videos/pencil-title.jpg" alt="" loading="lazy"><p><span class="t">0:00</span>Un lápiz y una hora de honestidad: ¿seguirá aquí tu producto dentro de un año?</p></li>
<li data-t="9.71"><img src="img/videos/pencil-bills.jpg" alt="" loading="lazy"><p><span class="t">0:09</span>Primero, las facturas: 300 € al mes.</p></li>
<li data-t="23.52"><img src="img/videos/pencil-time.jpg" alt="" loading="lazy"><p><span class="t">0:23</span>Luego la línea que casi todos se dejan: su tiempo. El coste real es de 1900 €.</p></li>
<li data-t="34.88"><img src="img/videos/pencil-income.jpg" alt="" loading="lazy"><p><span class="t">0:34</span>Seis salas a 50 € aportan 300 €. Las dos personas trabajan gratis.</p></li>
<li data-t="43.30"><img src="img/videos/pencil-levels.jpg" alt="" loading="lazy"><p><span class="t">0:43</span>Cuatro niveles, de afición a próspero. Ellos están en el punto de equilibrio.</p></li>
<li data-t="60.09"><img src="img/videos/pencil-target.jpg" alt="" loading="lazy"><p><span class="t">1:00</span>Para cubrir su tiempo: 38 salas a 50 €, o 10 a 190 €.</p></li>
<li data-t="68.32"><img src="img/videos/pencil-grant.jpg" alt="" loading="lazy"><p><span class="t">1:08</span>Una subvención de 11 400 € dura 38 meses, o seis si cuentas el tiempo.</p></li>
<li data-t="80.75"><img src="img/videos/pencil-turn.jpg" alt="" loading="lazy"><p><span class="t">1:20</span>Te toca: facturas, tiempo, ingresos.</p></li>
</ol>
</div>

### Un ejemplo resuelto :id=a-worked-example

Dos personas llevan una app de entradas para salas pequeñas. El proyecto es ficticio y los números son redondos, al mes:

| | Coste |
|---|---|
| Alojamiento y API | 120 € |
| Herramientas y suscripciones | 30 € |
| Contable y entidad legal | 150 € |
| **Facturas** | **300 €** |
| Dos personas, 40 horas cada una, a 20 € la hora | 1600 € |
| **Facturas y tiempo** | **1900 €** |

Seis salas que pagan 50 € aportan 300 €. El proyecto está en equilibrio y las dos personas trabajan gratis. Para ser sostenible a ese precio necesitan **38 salas**. A 190 € al mes necesitan **10**.

Ahora añade una subvención de 11 400 €. Contando solo las facturas, dura 38 meses. Contando el tiempo de las personas, dura **seis**. El segundo número es con el que hay que planificar.

La prueba convierte "necesitamos financiación" en preguntas en las que un equipo puede trabajar. ¿Podemos encontrar 38 salas? ¿Vale el producto 190 € para diez de ellas? ¿Podemos bajar las facturas?

## 3. ¿Quién paga, y por qué? :id=_3-who-pays-and-for-what

Un producto rara vez está solo. Forma parte de una cadena: la infraestructura hace posible el producto, alguien usa el producto para prestar un servicio, y el servicio ayuda a las personas del final. **La utilidad fluye en un sentido, y el valor vuelve en el otro para pagarlo todo.**

<div class="kbart" role="img" aria-label="Cuatro cajas en fila: infraestructura, producto, proveedor de servicios, usuarios. Una flecha por encima va de izquierda a derecha, con la etiqueta utilidad. Una flecha por debajo va de derecha a izquierda, con la etiqueta valor.">
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-weight="700"><text x="320" y="26" font-size="18" fill="#a5adde">Utilidad: registros, pruebas, servicio</text><path d="M20 48 H606" stroke="#7885ce" stroke-width="5" fill="none"/><path d="M604 36 L626 48 L604 60 Z" fill="#7885ce"/><g fill="#2a2a2a" stroke="#7885ce" stroke-width="2.5"><rect x="10" y="82" width="146" height="84" rx="12"/><rect x="168" y="82" width="146" height="84" rx="12"/><rect x="326" y="82" width="146" height="84" rx="12"/><rect x="484" y="82" width="146" height="84" rx="12"/></g><g font-size="19" fill="#f2f2ee"><text x="83" y="131" font-size="17">Infraestructura</text><text x="241" y="131">Producto</text><text x="399" y="120">Proveedor</text><text x="399" y="143">de servicios</text><text x="557" y="131">Usuarios</text></g><path d="M34 200 H620" stroke="#aaddaa" stroke-width="5" fill="none"/><path d="M36 188 L14 200 L36 212 Z" fill="#aaddaa"/><text x="320" y="238" font-size="18" fill="#aaddaa">Valor: pagos, financiación</text></g></svg>
</div>

Esta imagen viene de nuestros talleres de Web3. Lucas la construyó en directo en [una sesión de los talleres de Web3](https://learn.45b.io/calls/ch4en-sess3-2026-09-16?t=5295&d=4) (el enlace abre la grabación en ese punto): "Necesitamos un producto encima de la infraestructura y necesitamos empresas que usen los productos para prestar servicios a sus clientes."

El ejemplo era real:

| Eslabón de la cadena | Ejemplo | Qué añade |
|---|---|---|
| Infraestructura | Cardano | Un registro que cualquiera puede verificar y nadie puede cambiar a escondidas |
| Producto | [Reeve](https://cardanofoundation.org/case-studies/reeve), de la Cardano Foundation | Publica datos financieros on-chain |
| Proveedor de servicios | Grant Thornton, una firma de contabilidad y auditoría | Da fe de las cuentas de sus clientes |
| Usuarios | Sus clientes, y quienes dependen de esas cuentas | Confianza en los números |

La flecha de vuelta es como *debería* funcionar una cadena así. No se dibuja sola: en cada eslabón, alguien tiene que decidir cobrar y alguien tiene que aceptar pagar. Dos preguntas te ayudan a situar tu propio proyecto:

- **¿Dónde están los usuarios?** El valor solo se mueve si alguien al final se beneficia. Los primeros clientes más fáciles suelen ser los clientes de quien ya presta el servicio.
- **¿Durará la base?** Si el valor nunca llega a la infraestructura, todo lo que hay encima está en riesgo. El cierre de Blockfrost mostró cuántas apps pueden compartir un solo eslabón.

### Quien usa y quien paga suelen ser personas distintas :id=the-user-and-the-payer-are-often-different-people

| Quién paga | Por qué paga | Ejemplo |
|---|---|---|
| Usuarios | Algo que sienten enseguida | Una suscripción, una propina, una tarifa en un intercambio |
| Empresas | Llegar a gente, ahorrar dinero, reducir riesgos | Una campaña, un registro de auditoría, un contrato de soporte |
| Socios | El derecho a vender o construir sobre tu producto | Una licencia para un país |
| La comunidad | Mantener algo de lo que depende | Delegación, donaciones, tiempo voluntario |
| El tesoro o una subvención | Un bien público, o una primera versión | Catalyst, una retirada del tesoro |

Diseña para ambos. Quien usa tiene que sentir el beneficio, y quien paga tiene que verlo.

### Siete modelos, y dónde fallan :id=seven-models-and-where-they-break

[Productos vs. apps](products-vs-apps.md) explica cada uno de ellos. Así puedes elegir entre ellos:

| Modelo | Quién paga | Encaja cuando… | Falla cuando… |
|---|---|---|---|
| Valor por valor | Usuarios | Un [público pequeño y comprometido](https://www.descript.com/blog/article/what-is-value-for-value-v4v) adora el trabajo | El público es amplio y ocasional, o nadie lo pide |
| Streaming de valor | Usuarios | El uso es continuo: audio, vídeo, juego | La gente tiene que recargar una cartera antes de sentir ningún valor |
| Micropagos por uso | Usuarios, otro software | Cada uso tiene un precio claro y no hace falta cuenta | El coste de pagar se acerca al precio |
| Delegación | Simpatizantes, sin coste para ellos | Tienes una pool con stake suficiente para producir bloques con regularidad | La pool es pequeña y puede pasar épocas enteras sin un bloque |
| Tokens como membresía | Miembros, empresas asociadas | La ventaja vale la pena por sí misma | La gente solo lo compra para venderlo |
| Reparto de ingresos en un contrato | Quien hace transacciones | El volumen es estable y los colaboradores son conocidos | Hay poco volumen que repartir |
| Subvenciones | Tesoro, fundaciones | Estás construyendo la primera versión | Es el único ingreso |

Jonathan, operador de una stake pool, habló de la delegación en la call n.º 21: las pools dependen del volumen de transacciones. Sin él, no les queda nada con lo que financiar proyectos.

## 4. Cuatro formas de llegar :id=_4-four-ways-to-get-there

### Encontrar ingresos antes de construir · Ken-Erik :id=find-revenue-before-you-build-·-ken-erik

**La idea:** antes de cualquier código, sus equipos pusieron la idea por escrito, reunieron pequeñas cantidades de unos pocos inversores iniciales y firmaron con socios licenciatarios en distintos países. Cada socio pagó algo por adelantado y se comprometió a pagos anuales tras el lanzamiento. Según él, el resultado fue dos meses de trabajo a cambio de al menos un año de margen.

**Quién paga:** socios que ganarán dinero ellos mismos con el producto.

**Encaja cuando:** vendes a empresas, y el problema ya les cuesta dinero hoy.

**Cuidado con:** prometer un producto que quizá no entregues. Pon por escrito qué pasa si no sale, y busca asesoramiento legal antes de aceptar dinero de inversores.

**Qué aporta al diseño:** los socios abren sus puertas. Ken-Erik se sentó con el personal de una aseguradora y observó cómo gestionaban los documentos antes de diseñar nada. Eso es investigación con usuarios, pagada por el modelo de negocio.

### Construir lo que antes genere ingresos · AdaLink :id=build-what-earns-soonest-·-adalink

**La idea:** AdaLink hace campañas de marketing para proyectos de Cardano. Empezó con campañas para stake pools, pero puso primero las campañas de tokens porque podían traer ingresos más rápido. El equipo pasó dos años presentando el proyecto hasta su primera financiación, y desde entonces ha mantenido los costes muy bajos.

**Quién paga:** empresas que quieren llegar a usuarios.

**Encaja cuando:** tienes varias ideas y poco margen.

**Cuidado con:** dejar que el ingreso más rápido te aleje de la razón por la que empezaste. Nat también planteó una pregunta difícil: cuando las ventas van lentas, ¿es el producto o el mercado?

**El número que copiar:** el modelo de AdaLink está diseñado para que de uno a tres clientes de pago sostengan todo el negocio. Nat dejó claro que esto sigue sobre el papel. ¿Sabes cuál es tu número?

### Compartir la tarifa · GameChanger :id=share-the-fee-·-gamechanger

**La idea:** cuando una app construye una transacción a través de la cartera de GameChanger, una pequeña tarifa va a quienes la hicieron posible. Se alterna entre quien opera la infraestructura y quien trajo a ese usuario a Cardano. La referencia no caduca y cubre todas las apps a las que se conecta el usuario.

**Quién paga:** quien hace la transacción, un poco cada vez.

**Encaja cuando:** muchas partes contribuyen a una transacción, y hay volumen suficiente.

**Cuidado con:** el poco volumen, y las tarifas que la gente no nota hasta más tarde. Los pagos hechos directamente en la cartera, sin una app, quedan fuera de esta tarifa.

**El argumento más amplio de Adriano:** en Cardano, quien construye la transacción decide quién gana con ella, y él cree que por eso les cuesta tanto a los equipos de infraestructura. Los equipos de la sección 1 dieron otras razones, pero es una buena pregunta que hacerle a tu propio producto: ¿quién decide adónde va el dinero?

### Aprenderlo juntos · Gimbalabs :id=learn-it-together-·-gimbalabs

**La idea:** un producto todavía no es un negocio, y las habilidades para llegar ahí se pueden aprender en grupo. Gimbalabs empezó por sí misma: recortó costes, miró por qué podía cobrar y se registró como empresa de beneficio público, para poder firmar contratos y solicitar subvenciones.

**Quién paga:** depende del proyecto. Eso es lo que los participantes vienen a descubrir.

**Encaja cuando:** tienes algo que la gente usa y ni idea de por qué cobrar.

**Pruébalo:** el [Sustainability Hackathon](https://www.gimbalabs.com/sustainabilityhackathon) va de enero a junio, para hasta 30 equipos. Para optar a una recompensa, un equipo tiene que alcanzar su propio objetivo de sostenibilidad dos meses seguidos.

### Lo que tienen en común :id=what-they-have-in-common

Los cuatro deciden pronto **quién paga**, y dan forma al producto en torno a esa persona. Esa es también la visión de 45B. El flujo de dinero pertenece al recorrido del usuario, junto a la entrada y el soporte, y no a una presentación para inversores.

## 5. Sigue una tarifa :id=_5-follow-one-fee

Alguien usa una app para cambiar 100 ADA por un token. ¿Quién gana?

<div class="hvideo">
<iframe src="/explainers/follow-one-fee/" title="Sigue una tarifa: quién gana con un intercambio" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters">
<li data-t="8.85"><span class="n">1</span>La red</li>
<li data-t="16.17"><span class="n">2</span>La app</li>
<li data-t="18.73"><span class="n">3</span>La cartera</li>
<li data-t="22.04"><span class="n">4</span>El servicio de datos</li>
<li data-t="26.15"><span class="n">5</span>Quien enseñó al usuario</li>
<li data-t="30.75"><span class="n">6</span>¿Quién decide?</li>
</ol>
</div>

| Quién | ¿Gana? |
|---|---|
| **La red** | Sí. La tarifa de la transacción va a un fondo común que paga a las stake pools, a quienes delegan en ellas y al tesoro |
| **La app** | Solo si añade su propia tarifa |
| **La cartera** | Solo si añade su propia tarifa, o si la app comparte una |
| **La API que proporcionó los datos** | Solo si la app o la cartera paga un plan |
| **Quien enseñó al usuario qué es una cartera** | Casi nunca |

La primera línea es automática. **Todas las demás son una decisión de diseño**, y cuando nadie la toma, la respuesta es cero.

Antes de añadir una tarifa, ten en cuenta tres cosas:

- **Las tarifas pueden funcionar, y se pueden quitar.** Uniswap Labs, que hace la app más conocida del exchange Uniswap, ganó más de [50 millones de dólares con una tarifa en su web y su cartera](https://www.theblock.co/news/ecosystems/2024-08-13-uniswaps-cumulative-front-end-revenue-surpasses-50-million-310869). En diciembre de 2025 [puso esa tarifa a cero](https://support.uniswap.org/hc/en-us/articles/20131678274957) como parte de [un nuevo acuerdo con su comunidad](https://blog.uniswap.org/unification).
- **Los repartos muy pequeños son incómodos hoy en Cardano.** Cada pago tiene que llevar un mínimo de alrededor de 1 ADA, así que no puedes enviar un céntimo a cada una de cinco personas. Junta las partes y págalas de una vez, cada semana o cada mes.
- **Esto puede volverse más fácil.** Las [transacciones anidadas](https://product.cardano.intersectmbo.org/hardfork-planning/dijkstra/), previstas para la actualización Dijkstra, permiten que varias partes añadan cada una la suya a una sola transacción. Comprueba qué está activo antes de diseñar contando con ello.

## 6. Diseña la petición :id=_6-design-the-ask

Pedir dinero es una interfaz, y merece el mismo cuidado que la entrada de nuevos usuarios. En la call n.º 21 hablamos de carteras que ofrecen una opción de donación en sus ajustes. Tenerla ahí no basta: tiene que formar parte del recorrido.

**Ponla donde la gente la vea.** Wikipedia pasó su enlace de donación de escritorio de un menú plegado a la parte superior de la página. La gente tuvo [13 veces más probabilidades de hacer clic](https://www.mediawiki.org/wiki/Reading/Web/Improving_Donation_Touchpoints).

**Pide justo después del valor.** El mejor momento es cuando algo acaba de funcionar: un intercambio completado, un archivo entregado, una entrada escaneada. El peor es antes de que la persona haya visto lo que hace el producto.

**Sugiere una cantidad.** "Paga lo que quieras" suena generoso, pero obliga a la gente a decidir qué es justo. En [tres experimentos de campo](https://pmc.ncbi.nlm.nih.gov/articles/PMC3358869), a menudo compró menos gente cuando podía poner el precio que cuando el precio era fijo y bajo. La explicación de los autores es que la gente prefiere irse antes que sentirse tacaña. Ofrece dos o tres cantidades y deja el campo abierto.

**Di qué paga.** "Apóyanos" es vago. Algo como "2 ADA mantienen los servidores en marcha durante una hora" es fácil de imaginar (usa tu número real). Una dirección pública de la tesorería permite que cualquiera lo compruebe.

**Sigue pidiendo, con educación.** Thunderbird, la app de correo, atribuyó a mejores llamamientos y a una mayor cercanía con los donantes un [aumento del 21 % en las donaciones en 2021](https://www.ghacks.net/2022/05/15/thunderbirds-donation-drive-revenue-rose-21-in-2021/). Repite la petición de vez en cuando, haz que sea fácil descartarla y recuerda la respuesta.

| En lugar de… | Prueba… |
|---|---|
| Un enlace "Donar" en el pie de página | Una línea en la pantalla de éxito: "Esto ha sido gratis. ¿Quieres que siga siéndolo?" |
| Una tarifa que solo aparece en la cartera | La tarifa en la pantalla de revisión, con lo que paga |
| Una casilla ya marcada | Una elección clara, con "No, gracias" igual de fácil de encontrar |
| "Pásate a Pro" | "Exporta para tu contable: 5 ADA al mes" |

!> El dinero es por donde se cuela el diseño engañoso. Las tarifas ocultas, las casillas premarcadas y la culpa ("No, no me importa el open source") pueden dar más este mes, y cuestan confianza. Consulta "Ética y seguridad" en [Más allá del UCD](beyond-ucd.md).

## 7. Pruébalo antes de construirlo :id=_7-test-it-before-you-build-it

Un modelo de negocio es una suposición hasta que alguien paga. Puedes probarlo de forma tan barata como un prototipo:

1. **Pregunta por el pasado.** "¿Qué pagas hoy por esto?" te dice más que "¿pagarías por esto?"
2. **Muestra un precio.** Ponlo en la página de inicio o en un prototipo interactivo, y observa qué hace la gente cuando llega a él.
3. **Abre una puerta falsa.** Añade la opción de pago y cuenta los clics. Luego di con honestidad que aún no está lista, y ofrece avisar a la gente.
4. **Véndelo antes de terminarlo.** Un piloto firmado o un pedido anticipado es una prueba más sólida que cien registros.
5. **Hazlo a mano.** Envía tú mismo la factura a los tres primeros clientes, antes de escribir un contrato de pago.

Después, no pierdas de vista unos cuantos números:

- Cuánta gente **vuelve** al cabo de un mes
- Cuánta **paga**, y cuánta paga una segunda vez
- Tu **margen real**: el dinero que queda, dividido entre facturas y tiempo
- Qué parte de tus ingresos viene de tu **mayor pagador**. Si es una subvención, ya sabes en qué trabajar ahora

## 8. Durar no es solo cuestión de dinero :id=_8-lasting-is-not-only-about-money

- **Primero, baja las facturas.** Cada 50 € ahorrados son un cliente que no necesitas encontrar.
- **No te cuelgues de un solo gancho.** Usa interfaces estándar, para poder cambiar de proveedor de API, de alojamiento o de biblioteca de carteras en días y no en meses.
- **Comparte lo que es caro.** Los proyectos que necesitan el mismo servidor, auditoría o diseñador pueden pagarlo juntos.
- **El open source es una promesa, no un ingreso.** Permite que otros continúen el trabajo si paras. Por sí solo no paga el trabajo: el alojamiento, el soporte y el trabajo a medida sí pueden.
- **Adopta una forma legal cuando la necesites.** Las empresas necesitan a alguien con quien firmar. También trae impuestos y un contable, así que inclúyelos en tu prueba del lápiz.
- **La financiación también puede ser continua.** Algunos ecosistemas pagan ya herramientas compartidas [con ingresos del protocolo o rendimientos de staking](https://gitcoin.co/research/structural-funding-beyond-grants), en lugar de una subvención cada vez.
- **Planifica un buen final.** Si tienes que cerrar, la gente necesita aviso, una forma de exportar lo que es suyo y un lugar al que ir. Blockfrost dio a sus usuarios de mainnet dos meses de aviso e indicó servicios a los que pasarse.

Niels cerró la call n.º 18 con una idea más amplia. Las personas a las que llamamos usuarios también pueden ser **actores**: participan, contribuyen y son dueñas. Un producto cuya comunidad intervendría para salvarlo tiene algo que ningún modelo de ingresos da.

## 9. Tu plan de sostenibilidad de una página :id=_9-your-one-page-sustainability-plan

Copia esto, rellénalo con tu equipo y reserva una hora. Deja una línea en blanco si no lo sabes. Los espacios en blanco son tus próximos pasos.

```text
NUESTRO PRODUCTO, EN UNA FRASE:

DÓNDE ESTAMOS EN LA CADENA (infraestructura / producto / servicio / usuario):

QUIÉN LO USA:
QUIÉN PAGA (puede ser otra persona):
POR QUÉ PAGA, EN SUS PALABRAS:

PRUEBA DEL LÁPIZ, AL MES
  Facturas:
  Nuestro tiempo (horas x una tarifa justa):
  Ingresos hoy:
  Nivel actual (afición / equilibrio / sostenible / próspero):
  Nivel que queremos en 12 meses:
  Clientes de pago necesarios para llegar:
  Margen real, en meses:

EL MOMENTO EN QUE PEDIMOS DINERO (qué pantalla, justo después de qué):
QUÉ DECIMOS QUE PAGA:

LA PRUEBA MÁS BARATA QUE PODEMOS HACER ESTE MES:
QUÉ RESULTADO NOS HARÍA CAMBIAR DE OPINIÓN:

SI TUVIÉRAMOS QUE PARAR, QUÉ PASA CON NUESTROS USUARIOS:
```

## Te toca a ti :id=over-to-you

- **Rellena el plan** y [cuéntanos qué has descubierto](https://45b.io/#links), sobre todo si uno de estos modelos te funciona, o no te funcionó.
- **Da feedback sobre proyectos reales.** Trabajamos con proyectos de Cardano en su diseño, y necesitamos personas que miren los resultados y digan qué les parecen. Lleva unos minutos cada vez y no hace falta experiencia técnica ni de diseño. [Apúntate para dar feedback](/interventions#testing ':ignore').
- **Mira la conversación** que dio origen a esto: [call n.º 18](/calls/design-call-18-2026-12-11 ':ignore').

?> Gracias a Ken-Erik, Nat, Adriano, Newman, Niels y Jonathan por compartir abiertamente cómo piensan sobre esto.
