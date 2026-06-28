from model.model import Model

mdl = Model()
# mdl.buildGraph(8.3, 9.7)
# nodi, archi = mdl.getGraphDetails()
# print(f"noid:{nodi} -- archi:{archi}")
#
# archi=mdl.top5ArchiPesoMaggiore()
# for a in archi:
#     print(a)
#
# print(mdl.nCompConn())
# conn_max= mdl.maxCompConn()
# for i in conn_max:
#     print(i)

# mdl.buildGraphGenreYear("Fantasy", 2017, 2019)
# nodi, archi = mdl.getGraph1Details()
# print(f"noid:{nodi} -- archi:{archi}")
#
# print("="*60)
# lista, peso= mdl.camminoDimMassima()
# for l in lista:
#     print(l)
# print(len(lista))
# print("="*60)
# print(peso)

mdl.builidGraphRegisti2("USA", 400)
nodi, archi = mdl.getGraph2Details()
print(f"noid:{nodi} -- archi:{archi}")
top5Grado=mdl.top5nodiGradoMaggiore()
for t in top5Grado:
    print(f"{t}: {mdl._graph2.degree[t]}")

print("=" * 60)
print(mdl.num_comp_conn())

print(mdl.max_conn_comp2())
