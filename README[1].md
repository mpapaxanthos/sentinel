# Sentinel — Détecteur de pression rhétorique dans l'interview

> *« Sans intervalle, la réponse se rapproche du réflexe. »*  
> — Le Cri de l'Intervalle, Michalakis Papaxanthos (2026)

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Open Source](https://img.shields.io/badge/Open-Source-green.svg)]()
[![Langue](https://img.shields.io/badge/Langue-Français-red.svg)]()

---

## Qu'est-ce que Sentinel ?

Sentinel est un outil open source de **détection des abus rhétoriques dans l'interview journalistique**. Il attribue un code couleur en temps réel à la conduite d'un journaliste lors d'un entretien télévisé ou radiophonique :

| Couleur | Signal | Signification |
|---------|--------|---------------|
| 🟢 Vert | NEUTRE | Conduite loyale, échange équilibré |
| 🟠 Orange | ALERTE | Pression rhétorique notable |
| 🔴 Rouge | ABUS DÉTECTÉ | Déséquilibre manifeste, abus de position |

L'outil est né du roman de sciences cognitives **Le Cri de l'Intervalle** — une fiction qui explore la destruction du temps de latence cognitif par les algorithmes d'attention, et propose une riposte : une IA sentinelle opposée à une IA prédatrice.

---

## Pourquoi ce projet ?

Les outils existants mesurent **le temps de parole** (Pluralisme.fr, Arcom). Personne ne mesure encore **la qualité rhétorique de l'échange** — les techniques de déstabilisation qui empêchent une idée de s'exprimer pleinement :

- Interruptions répétées avant la fin du raisonnement
- Reformulation abusive de la réponse
- Délai de réponse imposé trop court (< 15 secondes)
- Questions multiples simultanées
- Présupposés négatifs intégrés dans la question
- Citations tronquées ou sorties de contexte
- Temps de parole inégal manifeste

Sentinel mesure ces indicateurs, les pondère, et produit un signal lisible — par les spectateurs, les interviewés, les chercheurs, et les régulateurs.

---

## Fonctionnement

### Mode manuel (checklist)
L'observateur coche les indicateurs détectés en temps réel. Le score se calcule automatiquement et le code couleur s'affiche.

### Mode IA (analyse de transcript)
Collez un extrait de transcript ou une description de l'échange. L'IA identifie les techniques rhétoriques, rend un verdict et propose un conseil à l'interviewé.

---

## Structure du dépôt

```
sentinel/
├── sentinel-journaliste.jsx   # Composant React — outil interactif complet
├── index.html                 # Page de présentation du projet
├── README.md                  # Ce fichier
└── LICENSE                    # AGPL v3
```

---

## Installation & utilisation

### En ligne
La version live est accessible sur : **[lecrideLintervalle.fr](https://lecrideLintervalle.fr)** *(à venir)*

### En local (React)
```bash
# Cloner le dépôt
git clone https://github.com/votre-compte/sentinel.git
cd sentinel

# Installer les dépendances
npm install react react-dom

# Lancer
npm start
```

### Intégration simple (HTML)
Le fichier `index.html` est autonome — aucune dépendance. Ouvrez-le directement dans un navigateur.

---

## Feuille de route

- [ ] **v1.0** — Checklist manuelle + analyse IA *(disponible)*
- [ ] **v1.1** — Transcription audio en temps réel (Whisper)
- [ ] **v1.2** — Détection automatique des interruptions par analyse audio
- [ ] **v1.3** — Tableau de bord historique par émission / chaîne / journaliste
- [ ] **v2.0** — Corrélation avec données de sondage (API instituts)
- [ ] **v2.1** — Extension navigateur pour replay TV

---

## Contribuer

Sentinel est un bien commun. Toutes les contributions sont bienvenues :

- **Chercheurs** — enrichir la méthodologie de scoring, publier des validations
- **Développeurs** — implémenter la transcription audio, l'extension navigateur
- **Journalistes** — tester l'outil sur des émissions réelles, remonter des cas
- **Juristes** — cadrage AGPL, saisine Arcom, droit européen des médias (EMFA)

Pour contribuer : fork → branche → pull request.  
Pour discuter : ouvrez une Issue.

---

## Gouvernance

Pour garantir l'indépendance politique de l'outil, toute modification de la **méthodologie de scoring** (ajout/suppression d'indicateurs, modification des pondérations) doit faire l'objet d'une discussion publique en Issue et d'un consensus entre contributeurs actifs.

Aucun parti politique, groupe médiatique ou annonceur ne peut sponsoriser le projet.

---

## Contexte scientifique

L'outil s'appuie sur les travaux suivants :

- Friston, K. (2010). *The free-energy principle: a unified brain theory.* Nature Reviews Neuroscience.
- Clark, A. (2013). *Whatever next? Predictive brains, situated agents.* Behavioral and Brain Sciences.
- Schultz, W. et al. (1997). *A neural substrate of prediction and reward.* Science.
- Crary, J. (2013). *24/7: Late capitalism and the ends of sleep.* Verso Books.
- Twenge, J. M. et al. (2019). *Media use and delay of gratification in adolescents.* Journal of Cognitive Development.

---

## Licence

Ce projet est distribué sous licence **GNU Affero General Public License v3.0**.

Cela signifie que toute utilisation, modification ou déploiement — y compris dans un service en ligne — oblige à publier le code source modifié sous la même licence. L'outil ne peut pas être approprié, fermé ou commercialisé sans restitution à la communauté.

Voir le fichier [LICENSE](./LICENSE) pour le texte complet.

---

## Auteur

**Michalakis Papaxanthos**  
Auteur du roman *Le Cri de l'Intervalle — Une IA sentinelle contre une IA prédatrice*  
Dépôt INPI e-Soleaù : n°DSO2026019581  
Contact : mppx.orl@gmail.com

---

*Sentinel est la démonstration concrète que la fiction peut devenir outil. Le roman pose le diagnostic ; le code propose la riposte.*
