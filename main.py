import json
datos = json.load(open("nba.json"))


1.

print(f"Vamos a empezar a hablar de la liga de baloncesto más famosa del mundo, es decir la {datos["empresa"]["nombre"]} o más bien conocida como {datos["empresa"]["siglas"]} y si te preguntas si ahora mismo esta activa la respuesta es ... {datos["empresa"]["activa"]}")

2.

print(f"Especialmente sobre mis equipos favoritos de la conferencia {datos["empresa"]["equipos"][0]["conferencia"]} como los {datos["empresa"]["equipos"][0]["nombre_equipo"]} y {datos["empresa"]["equipos"][1]["nombre_equipo"]}, ambos equipos marca de la {datos["empresa"]["siglas"]} ")

3.

print(f"Tambien vamos a hablar sobre la conferencia {datos["empresa"]["equipos"][2]["conferencia"]} y sus historicos equipos, los {datos["empresa"]["equipos"][2]["nombre_equipo"]} y los {datos["empresa"]["equipos"][3]["nombre_equipo"]} dos leyendas con mucha historia detras")

4.

print(f"Uno de los equipos mas destacados de los ultimos años son los {datos["empresa"]["equipos"][0]["nombre_equipo"]} ganadores de 6 titulos de la nba en el {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][0]["fecha"]}, {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][1]["fecha"]}, {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][2]["fecha"]}, {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][3]["fecha"]}, {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][4]["fecha"]} y {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][5]["fecha"]}")


5.

print(f"De entre los jugadores mas destacados y los principales participes tanto de ese doblete en el {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][3]["fecha"]} y {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][4]["fecha"]} como del campeonato del {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][5]["fecha"]} aparecen grandes estrellas de la {datos["empresa"]["siglas"]} como son {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][4]["jugadores_destacados"]} y {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][5]["jugadores_destacados"]}") 

6.


print(f"Actualmente los {datos["empresa"]["equipos"][0]["nombre_equipo"]} estan un poco de capa caida a pesar de aun tener grandes estrellas aunque ya, algo mas mayores..., un {datos["empresa"]["equipos"][0]["campeonatos_nba_ganados"][5]["jugadores_destacados"]} promediando {datos["empresa"]["equipos"][0]["jugadores_estrella"][0]["puntos_promedio"]} puntos por partido, un {datos["empresa"]["equipos"][0]["jugadores_estrella"][1]["nombre_jugador"]} cogiendo de media {datos["empresa"]["equipos"][0]["jugadores_estrella"][1]["rebotes_promedio"]} rebotes por partido y un {datos["empresa"]["equipos"][0]["jugadores_estrella"][2]["nombre_jugador"]} con {datos["empresa"]["equipos"][0]["jugadores_estrella"][2]["puntos_promedio"]} puntos y {datos["empresa"]["equipos"][0]["jugadores_estrella"][2]["asistencias_promedio"]} asistencias por partido de media")


7.

print(f"Otro equipo legendario serian {datos["empresa"]["equipos"][1]["nombre_equipo"]} los cuales han ganado 7 campeonatos de la {datos["empresa"]["siglas"]} destacando en la decada de {datos["empresa"]["equipos"][1]["campeonatos_nba_ganados"][0]["fecha"]} y la de los {datos["empresa"]["equipos"][1]["campeonatos_nba_ganados"][3]["fecha"]}")

8.

print(f"El gran numero de titulos es gracias a jugadores leyenda como los son {datos["empresa"]["equipos"][1]["campeonatos_nba_ganados"][1]["jugadores_destacados"]} con sus miticos ganchos, un  {datos["empresa"]["equipos"][1]["campeonatos_nba_ganados"][3]["jugadores_destacados"]} muy imponente para la epoca y como no... un {datos["empresa"]["equipos"][1]["campeonatos_nba_ganados"][5]["jugadores_destacados"]} legendario en todos los sentidos, al cual un grave accidente le aparto de la pista para siempre")

9.

print(f"{datos["empresa"]["equipos"][1]["nombre_equipo"]} es de los equipos con mas aficcion de la {datos["empresa"]["siglas"]} cosa que no es de extrañar ya que en los ultimos años ha contado con un {datos["empresa"]["equipos"][1]["jugadores_estrella"][0]["nombre_jugador"]} marcando {datos["empresa"]["equipos"][1]["jugadores_estrella"][0]["puntos_promedio"]} por partido y dando {datos["empresa"]["equipos"][1]["jugadores_estrella"][0]["asistencias_promedio"]} asistencias de media , y un {datos["empresa"]["equipos"][1]["jugadores_estrella"][1]["nombre_jugador"]} con {datos["empresa"]["equipos"][1]["jugadores_estrella"][1]["puntos_promedio"]} de puntos y {datos["empresa"]["equipos"][1]["jugadores_estrella"][1]["rebotes_promedio"]} de rebotes de media por partido cosa que encanta a los fans")

10.

print(f"No podemos hablar de la {datos["empresa"]["siglas"]} sin mencionar a dos equipos insignia y leyendas de la conferencia {datos["empresa"]["equipos"][2]["conferencia"]}, los famosisimos {datos["empresa"]["equipos"][2]["nombre_equipo"]} y los {datos["empresa"]["equipos"][3]["nombre_equipo"]} equipos los cuales marcaron una era")

11.

print(f"No hay nadie que piense en la era pasada de la {datos["empresa"]["siglas"]} y no se le venga a la cabeza los {datos["empresa"]["equipos"][2]["nombre_equipo"]} de {datos["empresa"]["equipos"][2]["jugadores_estrella"][0]["nombre_jugador"]} los cuales ganaron ni mas ni menos que 6 titulos de la {datos["empresa"]["siglas"]} entre los años {datos["empresa"]["equipos"][2]["campeonatos_nba_ganados"][0]["fecha"]} y {datos["empresa"]["equipos"][2]["campeonatos_nba_ganados"][5]["fecha"]}")

12.

print(f"Y no es para menos ya que leyendas como {datos["empresa"]["equipos"][2]["jugadores_estrella"][0]["nombre_jugador"]} promediaban {datos["empresa"]["equipos"][2]["jugadores_estrella"][0]["puntos_promedio"]} puntos y {datos["empresa"]["equipos"][2]["jugadores_estrella"][0]["rebotes_promedio"]} rebotes por partido cosa que era una locura para la epoca. \nEl junto a {datos["empresa"]["equipos"][3]["jugadores_estrella"][0]["nombre_jugador"]} de los {datos["empresa"]["equipos"][3]["nombre_equipo"]} el cual promediaba {datos["empresa"]["equipos"][3]["jugadores_estrella"][0]["puntos_promedio"]} puntos y {datos["empresa"]["equipos"][3]["jugadores_estrella"][0]["rebotes_promedio"]} en rebotes por partido revolvieron la conferencia {datos["empresa"]["equipos"][2]["conferencia"]}, la {datos["empresa"]["siglas"]} y el mundo")
