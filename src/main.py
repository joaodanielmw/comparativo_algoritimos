from grafo import GrafoAs, GrafoG
import gulosa
import astar

grafoG = GrafoG()
grafoAs = GrafoAs()

busca_astar = astar.AEstrela(grafoAs)
busca_astar.buscar(grafoAs.araucaria)

busca_gulosa = gulosa.Gulosa(grafoG)
busca_gulosa.buscar(grafoG.araucaria)