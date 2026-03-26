import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt 


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="boutique_senegal"
)

if connection.is_connected():
    print("connection réussi a la base de données!")
else:
     print("Erreur de connection")


requete1="""
SELECT p.nom_produit, SUM(v.quantite) AS total_vendu 
from Ventes v 
JOIN Produits p ON v.id_produit = p.id_produit
GROUP BY p.nom_produit
ORDER BY total_vendu DESC
"""

df_produits = pd.read_sql(requete1, connection)

print ("\n PRODUIT LES PLUS VENDUS : ")
print(df_produits)

plt.figure(figsize=(10,6))

plt.bar(df_produits['nom_produit'],
        df_produits['total_vendu'],
        color='steelblue')
plt.title('Produits les plus vendues', fontsize=16)
plt.xlabel('Produit',fontsize=12)
plt.ylabel('quantite vendu', fontsize=12)
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.show()

# Requête 2 - Chiffre d'affaires par mois
requete2 = """
SELECT MONTH(v.date_vente) AS mois,
       SUM(v.quantite * p.prix_unitaire) AS chiffre_affaires
FROM ventes v
JOIN produits p ON v.id_produit = p.id_produit
GROUP BY MONTH(v.date_vente)
ORDER BY mois
"""

df_mois = pd.read_sql(requete2, connection)

# On remplace les numéros par les noms des mois
df_mois['mois'] = df_mois['mois'].replace({
    1: 'Janvier', 2: 'Février', 3: 'Mars',
    4: 'Avril', 5: 'Mai', 6: 'Juin'
})

print("\n📊 CHIFFRE D'AFFAIRES PAR MOIS :")
print(df_mois)

# Graphique 2 - Courbe d'évolution
plt.figure(figsize=(10, 6))
plt.plot(df_mois['mois'], 
         df_mois['chiffre_affaires'], 
         color='green', 
         marker='o',
         linewidth=2)

plt.title("Évolution du chiffre d'affaires par mois", fontsize=16)
plt.xlabel('Mois', fontsize=12)
plt.ylabel("Chiffre d'affaires (FCFA)", fontsize=12)
plt.tight_layout()
plt.show()


# Requête 3 - Chiffre d'affaires par catégorie
requete3 = """
SELECT p.categorie,
       SUM(v.quantite * p.prix_unitaire) AS chiffre_affaires
FROM ventes v
JOIN produits p ON v.id_produit = p.id_produit
GROUP BY p.categorie
ORDER BY chiffre_affaires DESC
"""

df_categorie = pd.read_sql(requete3, connection)


print("\n📊 CHIFFRE D'AFFAIRES PAR CATÉGORIE :")
print(df_categorie)

# Graphique 3 - Camembert
plt.figure(figsize=(8, 8))
plt.pie(df_categorie['chiffre_affaires'],
        labels=df_categorie['categorie'],
        autopct='%1.1f%%',
        colors=['steelblue', 'green', 'orange', 'red'])

plt.title("Répartition du chiffre d'affaires par catégorie", fontsize=16)
plt.tight_layout()
plt.show()