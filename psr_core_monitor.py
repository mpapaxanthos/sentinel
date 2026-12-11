#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# ==============================================================================
# LITERARY & CONCEPTUAL CONTEXT:
# This algorithm is the functional core of the novel-concept "Le Cri
# de l'Intervalle" (The Cry of the Interval) by Dr Michalakis Papaxanthos.
# The complete literary framework, clinical notes, and conceptual architecture
# are legally protected under a global Soleau Envelope (Enveloppe Soleau - INPI,
# France) filed on 2026-05-26. Dépôt INPI e-Soleaù : n°DSO2026019581
# For a comprehensive understanding of the cognitive, physiological, and
# societal implications of this module, please refer to the complete work.
# ==============================================================================
# CORE ENGINE: COGNITIVE PROTECTION AND INTEGRITY PROTOCOL
# PSR: Prefrontal Shield Regulator
# SYSTEM SPECIFICATION - PRODUCTION STANDARD (COMPLIANT WITH 2026 REGULATIONS)
# ==============================================================================
# Software Core Implementation - Copyright (c) 2026 Dr Michalakis Papaxanthos
# Contact : mppx.orl@gmail.com
# MIT License (see standard terms)
#
# INDUSTRIAL PROPERTY NOTICE:
# While this specific Python implementation is open-source under the MIT License,
# the underlying conceptual frameworks, metrics, and terminology are protected
# trademarks registered with INPI (France):
# - Trademark "label de qualité cognitive (LQC)"    : Application No. 5261611 (2026-05-25)
# - Trademark "protocole PSR"                       : Application No. 5261968 (2026-05-26)
# - Trademark "score de décence attentionnelle"      : Application No. 5261972 (2026-05-26)
# ==============================================================================

import math
from typing import Dict, Any, Optional


class PSRCoreMonitorEngine:
    """
    Noyau algorithmique du protocole PSR (Prefrontal Shield Regulator).

    ACRONYME SPECIFICATION :
    PSR = Prefrontal Shield Regulator (Régulateur de Bouclier Préfrontal).

    FONCTION :
    Analyse les signaux comportementaux des flux de données en temps réel
    pour appliquer les fenêtres de friction thérapeutique requises selon la
    neurophysiologie de l'utilisateur.

    SIGNAUX ENTRANTS :
    - AGGRESSIVE_INTERRUPTION : rupture cinétique du flux de parole
    - SEMANTIC_EVASION        : déviation sémantique mesurée par distance vectorielle
    - PASSIVE_DECAY           : événement neutre, retour à l'homéostasie cognitive

    SIGNAUX SORTANTS :
    - ALLOW                   : flux autorisé, interstice préservé
    - PSR_INTERCEPT_ACTIVE    : friction thérapeutique déclenchée

    CODE COULEUR LQC (Label de Qualité Cognitive) :
    - VERT   : score < 35  — Interstice préservé
    - ORANGE : score < 70  — Risque de saturation cognitive
    - ROUGE  : score >= 70 — Violation du score de décence attentionnelle

    PROFILS NEURO-DÉVELOPPEMENTAUX :
    - SYNAPTIQUE    : âge < 12 ans  — facteur sévérité ×2.0, latence 8s
    - MYÉLINE       : âge < 25 ans  — facteur sévérité ×1.5, latence 4s
    - HOMÉOSTASIQUE : âge >= 25 ans — facteur sévérité ×1.0, latence 1s

    RÉFÉRENCES SCIENTIFIQUES :
    - Friston, K. (2010). The free-energy principle. Nature Reviews Neuroscience.
    - Clark, A. (2013). Whatever next? Predictive brains. Behavioral and Brain Sciences.
    - Schultz, W. et al. (1997). A neural substrate of prediction and reward. Science.
    - Crary, J. (2013). 24/7: Late capitalism and the ends of sleep. Verso Books.
    - Twenge, J.M. et al. (2019). Media use and delay of gratification. J. Cognitive Dev.
    """

    def __init__(
        self,
        base_evasion_threshold: float = 0.65,
        interruption_penalty: float = 15.0
    ):
        """
        Initialise le moteur de régulation attentionnelle.

        :param base_evasion_threshold: Distance sémantique maximale tolérée (0.0 à 1.0)
        :param interruption_penalty:   Poids de la pénalité pour rupture cinétique du flux
        """
        self.base_evasion_threshold = base_evasion_threshold
        self.interruption_penalty = interruption_penalty
        self.participants: Dict[str, Dict[str, Any]] = {}

    def register_participant(self, name: str, role: str) -> None:
        """
        Enregistre les acteurs du débat dans le pool de surveillance.

        :param name: Identifiant unique / nom du participant
        :param role: Rôle dans le système (ex: 'Candidat', 'Journaliste')
        """
        self.participants[name] = {
            'role': role,
            'manipulation_score': 0.0,
            'interruptions_committed': 0,
            'evasions_detected': 0,
            'attentional_saturation': 0.0
        }

    def _get_neuro_profile(self, age: int) -> Dict[str, Any]:
        """
        Matrice d'interception du protocole PSR inspirée de la littérature neuroscientifique (hypothèse non validée).
        Détermine le facteur de sévérité et la latence requise selon la tranche d'âge.

        :param age: Âge de l'utilisateur cible
        :return:    Dictionnaire contenant le nom du profil, le facteur de sévérité
                    et la latence thérapeutique en secondes
        """
        if age < 12:
            return {"name": "SYNAPTIQUE",    "severity_factor": 2.0, "latency_seconds": 8.0}
        elif age < 25:
            return {"name": "MYÉLINE",       "severity_factor": 1.5, "latency_seconds": 4.0}
        else:
            return {"name": "HOMÉOSTASIQUE", "severity_factor": 1.0, "latency_seconds": 1.0}

    def analyze_event(
        self,
        speaker: str,
        event_type: str,
        metadata: Dict[str, Any],
        user_age: int = 30
    ) -> Dict[str, Any]:
        """
        Analyse les ruptures cinétiques et sémantiques du flux en temps réel.
        Ajuste les indices de saturation selon le profil neuro-développemental.

        :param speaker:    Nom du participant actif à l'origine de l'événement
        :param event_type: Nature du signal :
                           'AGGRESSIVE_INTERRUPTION' | 'SEMANTIC_EVASION' | 'PASSIVE_DECAY'
        :param metadata:   Conteneur de métriques contextuelles
                           (ex: {'vector_distance': 0.85} pour SEMANTIC_EVASION)
        :param user_age:   Âge de l'utilisateur cible pour la modulation préfrontale
        :return:           Dictionnaire d'action PSR avec latence et profil appliqué
        """
        p = self.participants.get(speaker)
        if not p:
            return {"action": "ALLOW", "latency_required": 0.0, "profile_applied": "NONE"}

        profile = self._get_neuro_profile(user_age)
        factor  = profile["severity_factor"]

        if event_type == "AGGRESSIVE_INTERRUPTION":
            p['interruptions_committed'] += 1
            p['manipulation_score']      += (self.interruption_penalty * factor)
            p['attentional_saturation']  += (10.0 * factor)

        elif event_type == "SEMANTIC_EVASION":
            distance           = metadata.get('vector_distance', 0.0)
            adjusted_threshold = self.base_evasion_threshold / factor

            if distance > adjusted_threshold:
                p['evasions_detected']  += 1
                deviation                = (distance - adjusted_threshold) * 100
                p['manipulation_score'] += math.ceil(deviation * factor)
                p['attentional_saturation'] += (deviation * 0.5 * factor)
            else:
                # Dissipation passive si l'orateur respecte le cadre sémantique
                p['manipulation_score']     -= (5.0 / factor)
                p['attentional_saturation'] -= (2.5 / factor)

        else:
            # PASSIVE_DECAY ou tout événement neutre :
            # retour progressif à l'homéostasie cognitive
            p['manipulation_score']     -= (5.0 / factor)
            p['attentional_saturation'] -= (2.5 / factor)

        # Normalisation stricte sur l'échelle [0.0 – 100.0]
        p['manipulation_score']     = min(100.0, max(0.0, p['manipulation_score']))
        p['attentional_saturation'] = min(100.0, max(0.0, p['attentional_saturation']))

        # Déclenchement de l'interception active PSR si seuil critique franchi
        # Interception à 50 : dans la moitié haute de la zone ORANGE, on prépare la
        # friction avant d'atteindre le rouge (seuil heuristique, non validé).
        if p['manipulation_score'] > 50.0:
            return {
                "action":           "PSR_INTERCEPT_ACTIVE",
                "latency_required": profile["latency_seconds"],
                "profile_applied":  profile["name"]
            }

        return {
            "action":           "ALLOW",
            "latency_required": 0.0,
            "profile_applied":  profile["name"]
        }

    def get_color_signal(self, name: str) -> Optional[str]:
        """
        Extrait le signal colorimétrique dynamique destiné à l'interface LQC.

        :param name: Nom du candidat ou journaliste surveillé
        :return:     Chaîne d'état visuelle-linguistique ou None si inconnu
        """
        if name not in self.participants:
            return None
        # Seuils heuristiques (hypothèses de conception, à calibrer sur données réelles) :
        # VERT < 35 : gratifie (interstice préservé) ; ORANGE 35-70 : large zone qui prépare ;
        # ROUGE >= 70 : alerte.
        score = self.participants[name]['manipulation_score']
        if score < 35.0:
            return "VERT (LQC Validé : Interstice préservé)"
        elif score < 70.0:
            return "ORANGE (Alerte PSR : Risque de saturation cognitive)"
        else:
            return "ROUGE (Danger : Violation du score de décence attentionnelle)"

    def get_full_report(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Retourne le rapport complet d'un participant : scores, compteurs et signal LQC.

        :param name: Nom du participant
        :return:     Dictionnaire de rapport ou None si inconnu
        """
        if name not in self.participants:
            return None

        p = self.participants[name]
        return {
            "name":                  name,
            "role":                  p['role'],
            "manipulation_score":    round(p['manipulation_score'], 2),
            "attentional_saturation": round(p['attentional_saturation'], 2),
            "interruptions_committed": p['interruptions_committed'],
            "evasions_detected":     p['evasions_detected'],
            "color_signal":          self.get_color_signal(name)
        }


# ==============================================================================
# EXEMPLE D'UTILISATION
# ==============================================================================
if __name__ == "__main__":
    engine = PSRCoreMonitorEngine()

    engine.register_participant("Journaliste_A", "Journaliste")
    engine.register_participant("Candidat_B",    "Candidat")

    # Simulation d'un échange tendu
    engine.analyze_event("Journaliste_A", "AGGRESSIVE_INTERRUPTION", {}, user_age=45)
    engine.analyze_event("Journaliste_A", "AGGRESSIVE_INTERRUPTION", {}, user_age=45)
    engine.analyze_event("Journaliste_A", "SEMANTIC_EVASION", {"vector_distance": 0.90}, user_age=45)
    engine.analyze_event("Candidat_B",    "SEMANTIC_EVASION", {"vector_distance": 0.30}, user_age=45)
    engine.analyze_event("Journaliste_A", "AGGRESSIVE_INTERRUPTION", {}, user_age=45)

    print("\n── RAPPORT PSR ──────────────────────────────────────")
    for participant in ["Journaliste_A", "Candidat_B"]:
        report = engine.get_full_report(participant)
        print(f"\n{report['name']} ({report['role']})")
        print(f"  Score de manipulation     : {report['manipulation_score']}")
        print(f"  Saturation attentionnelle : {report['attentional_saturation']}")
        print(f"  Interruptions commises    : {report['interruptions_committed']}")
        print(f"  Évasions détectées        : {report['evasions_detected']}")
        print(f"  Signal LQC                : {report['color_signal']}")
    print()
