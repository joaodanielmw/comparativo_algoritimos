class Vertice:
  def __init__(self, rotulo, distancia_objetivo):
    self.rotulo = rotulo
    self.visitado = False
    self.distancia_objetivo = distancia_objetivo
    self.adjacentes = []

  def adiciona_adjacente(self, adjacente):
    self.adjacentes.append(adjacente)

  def mostra_adjacentes(self):
    for i in self.adjacentes:
      print(i.vertice.rotulo, i.custo)

class AdjacenteAs:
  def __init__(self, vertice, custo):
    self.vertice = vertice
    self.custo = custo
    self.distancia_aestrela = vertice.distancia_objetivo + self.custo

class AdjacenteG:
  def __init__(self, vertice, custo):
    self.vertice = vertice
    self.custo = custo

class GrafoAs:
  porto_uniao    = Vertice('Porto União', 203)
  paulo_frontin  = Vertice('Paulo Frontin', 172)
  irati          = Vertice('Irati', 139)
  sao_mateus     = Vertice('São Mateus do Sul', 123)
  tres_barras    = Vertice('Três Barras', 131)
  canoinhas      = Vertice('Canoinhas', 141)
  palmeira       = Vertice('Palmeira', 59)
  campo_largo    = Vertice('Campo Largo', 27)
  balsa_nova     = Vertice('Balsa Nova', 41)
  contenda       = Vertice('Contenda', 39)
  lapa           = Vertice('Lapa', 74)
  mafra          = Vertice('Mafra', 94)
  tijucas        = Vertice('Tijucas do Sul', 56)
  araucaria      = Vertice('Araucária', 23)
  sao_jose       = Vertice('São José dos Pinhais', 13)
  curitiba       = Vertice('Curitiba', 0)

  porto_uniao.adiciona_adjacente(AdjacenteAs(paulo_frontin, 46))
  porto_uniao.adiciona_adjacente(AdjacenteAs(sao_mateus, 87))
  porto_uniao.adiciona_adjacente(AdjacenteAs(canoinhas, 78))

  paulo_frontin.adiciona_adjacente(AdjacenteAs(porto_uniao, 46))
  paulo_frontin.adiciona_adjacente(AdjacenteAs(irati, 57))

  irati.adiciona_adjacente(AdjacenteAs(paulo_frontin, 57))
  irati.adiciona_adjacente(AdjacenteAs(palmeira, 75))

  palmeira.adiciona_adjacente(AdjacenteAs(irati, 75))
  palmeira.adiciona_adjacente(AdjacenteAs(campo_largo, 55))
  palmeira.adiciona_adjacente(AdjacenteAs(contenda, 77))

  campo_largo.adiciona_adjacente(AdjacenteAs(palmeira, 55))
  campo_largo.adiciona_adjacente(AdjacenteAs(balsa_nova, 22))

  balsa_nova.adiciona_adjacente(AdjacenteAs(campo_largo, 22))
  balsa_nova.adiciona_adjacente(AdjacenteAs(contenda, 19))
  balsa_nova.adiciona_adjacente(AdjacenteAs(curitiba, 29))

  contenda.adiciona_adjacente(AdjacenteAs(palmeira, 77))
  contenda.adiciona_adjacente(AdjacenteAs(balsa_nova, 19))
  contenda.adiciona_adjacente(AdjacenteAs(lapa, 26))
  contenda.adiciona_adjacente(AdjacenteAs(araucaria, 18))

  sao_mateus.adiciona_adjacente(AdjacenteAs(porto_uniao, 87))
  sao_mateus.adiciona_adjacente(AdjacenteAs(tres_barras, 43))
  sao_mateus.adiciona_adjacente(AdjacenteAs(lapa, 60))

  tres_barras.adiciona_adjacente(AdjacenteAs(sao_mateus, 43))
  tres_barras.adiciona_adjacente(AdjacenteAs(canoinhas, 12))

  canoinhas.adiciona_adjacente(AdjacenteAs(porto_uniao, 78))
  canoinhas.adiciona_adjacente(AdjacenteAs(tres_barras, 12))
  canoinhas.adiciona_adjacente(AdjacenteAs(mafra, 66))

  mafra.adiciona_adjacente(AdjacenteAs(canoinhas, 66))
  mafra.adiciona_adjacente(AdjacenteAs(lapa, 57))
  mafra.adiciona_adjacente(AdjacenteAs(tijucas, 99))

  lapa.adiciona_adjacente(AdjacenteAs(sao_mateus, 60))
  lapa.adiciona_adjacente(AdjacenteAs(mafra, 57))
  lapa.adiciona_adjacente(AdjacenteAs(contenda, 26))

  tijucas.adiciona_adjacente(AdjacenteAs(mafra, 99))
  tijucas.adiciona_adjacente(AdjacenteAs(sao_jose, 49))

  araucaria.adiciona_adjacente(AdjacenteAs(contenda, 18))
  araucaria.adiciona_adjacente(AdjacenteAs(curitiba, 37))
  araucaria.adiciona_adjacente(AdjacenteAs(sao_jose, 51))

  sao_jose.adiciona_adjacente(AdjacenteAs(tijucas, 49))
  sao_jose.adiciona_adjacente(AdjacenteAs(araucaria, 51))
  sao_jose.adiciona_adjacente(AdjacenteAs(curitiba, 15))

  curitiba.adiciona_adjacente(AdjacenteAs(balsa_nova, 29))
  curitiba.adiciona_adjacente(AdjacenteAs(araucaria, 37))
  curitiba.adiciona_adjacente(AdjacenteAs(sao_jose, 15))


class GrafoG:
  porto_uniao    = Vertice('Porto União', 203)
  paulo_frontin  = Vertice('Paulo Frontin', 172)
  irati          = Vertice('Irati', 139)
  sao_mateus     = Vertice('São Mateus do Sul', 123)
  tres_barras    = Vertice('Três Barras', 131)
  canoinhas      = Vertice('Canoinhas', 141)
  palmeira       = Vertice('Palmeira', 59)
  campo_largo    = Vertice('Campo Largo', 27)
  balsa_nova     = Vertice('Balsa Nova', 41)
  contenda       = Vertice('Contenda', 39)
  lapa           = Vertice('Lapa', 74)
  mafra          = Vertice('Mafra', 94)
  tijucas        = Vertice('Tijucas do Sul', 56)
  araucaria      = Vertice('Araucária', 23)
  sao_jose       = Vertice('São José dos Pinhais', 13)
  curitiba       = Vertice('Curitiba', 0)

  porto_uniao.adiciona_adjacente(AdjacenteG(paulo_frontin, 46))
  porto_uniao.adiciona_adjacente(AdjacenteG(sao_mateus, 87))
  porto_uniao.adiciona_adjacente(AdjacenteG(canoinhas, 78))

  paulo_frontin.adiciona_adjacente(AdjacenteG(porto_uniao, 46))
  paulo_frontin.adiciona_adjacente(AdjacenteG(irati, 57))

  irati.adiciona_adjacente(AdjacenteG(paulo_frontin, 57))
  irati.adiciona_adjacente(AdjacenteG(palmeira, 75))

  palmeira.adiciona_adjacente(AdjacenteG(irati, 75))
  palmeira.adiciona_adjacente(AdjacenteG(campo_largo, 55))
  palmeira.adiciona_adjacente(AdjacenteG(contenda, 77))

  campo_largo.adiciona_adjacente(AdjacenteG(palmeira, 55))
  campo_largo.adiciona_adjacente(AdjacenteG(balsa_nova, 22))

  balsa_nova.adiciona_adjacente(AdjacenteG(campo_largo, 22))
  balsa_nova.adiciona_adjacente(AdjacenteG(contenda, 19))
  balsa_nova.adiciona_adjacente(AdjacenteG(curitiba, 29))

  contenda.adiciona_adjacente(AdjacenteG(palmeira, 77))
  contenda.adiciona_adjacente(AdjacenteG(balsa_nova, 19))
  contenda.adiciona_adjacente(AdjacenteG(lapa, 26))
  contenda.adiciona_adjacente(AdjacenteG(araucaria, 18))

  sao_mateus.adiciona_adjacente(AdjacenteG(porto_uniao, 87))
  sao_mateus.adiciona_adjacente(AdjacenteG(tres_barras, 43))
  sao_mateus.adiciona_adjacente(AdjacenteG(lapa, 60))

  tres_barras.adiciona_adjacente(AdjacenteG(sao_mateus, 43))
  tres_barras.adiciona_adjacente(AdjacenteG(canoinhas, 12))

  canoinhas.adiciona_adjacente(AdjacenteG(porto_uniao, 78))
  canoinhas.adiciona_adjacente(AdjacenteG(tres_barras, 12))
  canoinhas.adiciona_adjacente(AdjacenteG(mafra, 66))

  mafra.adiciona_adjacente(AdjacenteG(canoinhas, 66))
  mafra.adiciona_adjacente(AdjacenteG(lapa, 57))
  mafra.adiciona_adjacente(AdjacenteG(tijucas, 99))

  lapa.adiciona_adjacente(AdjacenteG(sao_mateus, 60))
  lapa.adiciona_adjacente(AdjacenteG(mafra, 57))
  lapa.adiciona_adjacente(AdjacenteG(contenda, 26))

  tijucas.adiciona_adjacente(AdjacenteG(mafra, 99))
  tijucas.adiciona_adjacente(AdjacenteG(sao_jose, 49))

  araucaria.adiciona_adjacente(AdjacenteG(contenda, 18))
  araucaria.adiciona_adjacente(AdjacenteG(curitiba, 37))
  araucaria.adiciona_adjacente(AdjacenteG(sao_jose, 51))

  sao_jose.adiciona_adjacente(AdjacenteG(tijucas, 49))
  sao_jose.adiciona_adjacente(AdjacenteG(araucaria, 51))
  sao_jose.adiciona_adjacente(AdjacenteG(curitiba, 15))

  curitiba.adiciona_adjacente(AdjacenteG(balsa_nova, 29))
  curitiba.adiciona_adjacente(AdjacenteG(araucaria, 37))
  curitiba.adiciona_adjacente(AdjacenteG(sao_jose, 15))