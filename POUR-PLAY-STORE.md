# Mettre à jour la version installée depuis Google Play

Le ZIP et l’APK de ce dépôt sont signés avec la clé d’envoi Metal Track. Google Play utilise sa propre clé de signature pour la version qu’il distribue. Un APK de ce dépôt peut donc être refusé par-dessus une installation Play Store, même si son numéro est plus récent.

## Fichier à déposer

[Télécharger metal-track-4.46.1.aab](https://github.com/Bloodie84/metaltrack-apk/raw/main/metal-track-4.46.1.aab) — 36 656 046 octets, version 4.46.1, versionCode 124, paquet `app.metaltrack.mobile`, arm64-v8a.

Ce fichier vient de la compilation `v4.46.1-build192`, source `532fb48ccb0d6ca3d73d635c3e9ebca83f4bd46e`. Il est signé avec la clé d’envoi du projet. SHA-256 du fichier : `732dec169e52b4a3bfe30842e6dbc516a26782ff7eaca7a9eda657bce59d8144`. Le fichier de désobscurcissement R8 est déjà inclus dans les métadonnées du bundle.

## Envoyer la mise à jour

1. Dans Play Console, ouvrir **Metal Track**, puis le **canal de test déjà utilisé**.
2. Créer une nouvelle version et importer `metal-track-4.46.1.aab`. Contrôler que la console accepte le code 124 et la clé d’envoi.
3. Ajouter les notes ci-dessous, enregistrer, puis suivre les étapes d’examen et de déploiement proposées par Google pour ce canal.
4. Lorsque Google a rendu la version disponible, ouvrir la fiche Metal Track dans le Play Store avec le compte inscrit au test et choisir **Mettre à jour**. L’application existante et ses données sont conservées lors de cette mise à jour.

L’AAB est un fichier destiné à Play Console ; il ne s’installe pas directement en l’ouvrant sur le téléphone. La préparation de ce fichier ne signifie pas qu’il a été envoyé ou validé par Google.

## Notes de version

GPS compact à droite du lever/coucher, avec satellites reçus et utilisés. Calques permet de masquer séparément Soleil et GPS. Photos du forum allégées ; sauvegardes et téléchargements pays renforcés ; localisations contradictoires suspendues et liens de catalogues rétablis.
