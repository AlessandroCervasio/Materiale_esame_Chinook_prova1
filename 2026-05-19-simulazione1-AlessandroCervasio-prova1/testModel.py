from model.artist import Artist
from model.model import Model
from model.playlist import Playlist

mdl = Model()
# mdl.buildGraph(1)
# print(mdl.getGraphDetails()[0])
# print(mdl.getGraphDetails()[1])
# artista, influenza = mdl.calcolaArtistaPiuInfluente()
# print(f"{artista.Name}-- {influenza}")
#
# artista1=Artist(1, "AC/DC")
# artisti= mdl.longestPathArtisti(artista1)
# for a in artisti:
#     print (a.Name)
# print("="*60)
# longest_peso=mdl.maxPathArtistiPesoASC(artista1)
# for l in longest_peso:
#     print(l.Name)
#
# print ("="*60)
# print ("1) PROVE SIMILI ALLE SIMULAZIONI DI ALTRI ANNI")
#
# mdl.buildGraphCustomersCountryGenre("USA", 1)
#
# print(mdl.getGraph1Details()[0])
# print(mdl.getGraph1Details()[1])
#
# print ("numero comp connesse:")
# print(mdl.nCompConn1())
#
# comp_conn_max_ord=mdl.maxCompConnOrdDegree()
# for c in comp_conn_max_ord:
#     print(f"{c} -- {mdl._graph1.degree[c]}")
#
# print ("====")
# ricorsiva_k_clienti = mdl.gruppoKClienti(3, 1)
# for r in ricorsiva_k_clienti:
#     print(r)

# print ("="*60)
# print ("PROVA 2")
# mdl.buildGraphPlaylist(1, 200000)
# print(mdl.getGraph2Details()[0])
# print(mdl.getGraph2Details()[1])
#
# list= mdl.getListaPlaylistOrdineRilevanza()
# for l in list:
#     print(l)
#
# print ("="*60)
# play= Playlist(1, "Music" )
# ricorsiva_plst=mdl.percorsoPlaylist(play)
# for r in ricorsiva_plst[0]:
#     print (r)
# print (ricorsiva_plst[1])


mdl.buildGraphBillingCountries(1, 2021)

print(mdl.getGraph3Details()[0])
print(mdl.getGraph3Details()[1])

archi_p_max = mdl.getArchiPesoMaggiore()
for a in archi_p_max:
    print(f"{a[0]} -> {a[1]}")

print("=" * 60)
nodo_max_deg = mdl.getNodoGradoMassimo()
print (nodo_max_deg)
print ("="*60)
comp_conn_max_cond=mdl.maxCompConnOrdDESSpesaTotaleNelGenere(1, 2022)
for a in comp_conn_max_cond:
    print(a)



print ("="*60)

print ("Ricorsiva")

cammino_ricorsiva= mdl.camminoBillingYear(1, 2021)
for c in cammino_ricorsiva:
    print(c)