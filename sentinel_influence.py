#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# ==============================================================================
# LITERARY & CONCEPTUAL CONTEXT:
# This algorithm is the functional core of the novel-concept "La Veille des Anges"
# (The Angels' Vigil) by Dr Michalakis Papaxanthos — Tome 2 of the diptych
# initiated by "Le Cri de l'Intervalle" (Enveloppe e-Soleaù INPI n°DSO2026019581,
# filed 2026-05-28). The complete literary framework, clinical notes, and
# conceptual architecture are legally protected under the same Soleau Envelope.
# For a comprehensive understanding of the cognitive, physiological, and societal
# implications of this module, please refer to the complete work.
# GitHub: https://github.com/mpapaxanthos/sentinel
# ==============================================================================
# CORE MODULE 02: SENTINEL-INFLUENCE (Information Integrity Protocol)
# Extension du protocole PSR — Mesure de l'abus informationnel marchand
# SYSTEM SPECIFICATION - PRODUCTION STANDARD (COMPLIANT WITH 2026 REGULATIONS)
# ==============================================================================
# Software Core Implementation - Copyright (c) 2026 Dr Michalakis Papaxanthos
# MIT License (see standard terms)
#
# INDUSTRIAL PROPERTY NOTICE:
# While this specific Python implementation is open-source under the MIT License,
# the underlying conceptual frameworks, metrics, and terminology are protected
# trademarks registered or pending registration with INPI (France):
# - Trademark "Sentinel-Influence"           : Application No. 5268176 (2026-06-13)
#   Classes 42 (services technologiques) + 44 (services médicaux/sanitaires)
# - Trademark "protocole PSR"                : Application No. 5261968 (2026-05-26)
# - Trademark "label de qualité cognitive (LQC)" : Application No. 5261611 (2026-05-25)
# - Trademark "score de décence attentionnelle"  : Application No. 5261972 (2026-05-26)
# ==============================================================================

# AVERTISSEMENT : les références de la liste sanitaire ci-dessous sont des
# catégories d'exemple destinées à illustrer la méthode. Les noms d'autorités
# (ANSM, ANSES, DGCCRF) situent le cadre institutionnel ; aucune alerte, date
# ou décision réelle n'est visée, ni aucune personne, compte ou marque.

import time
from typing import Dict, Any, List

RISK_ORDER = {"FAIBLE": 0,"MODÉRÉ": 1,"ÉLEVÉ": 2, "CRITIQUE": 3}

class SentinelInfluenceEngine:
    """
    Moteur d'audit informationnel en temps réel.

    ACRONYME SPECIFICATION :
    Sentinel-Influence = Sentinelle de l'Intégrité Informationnelle Marchande.

    FONCTION :
    Croise les allégations des flux promotionnels avec les alertes sanitaires
    européennes (RAPEX, ANSM, ANSES, DGCCRF) pour restaurer l'intervalle
    préfrontal érodé par l'ingénierie persuasive des plateformes numériques.

    CORPUS D'ENTRAÎNEMENT :
    Catalogue Agathe Mercier — 104 dossiers individuels classifiés par
    mécanisme cognitif exploité, secteur d'activité et niveau de risque
    sanitaire documenté.
    """

    def __init__(self):
        self.sanitary_blacklist = {
            "quinone_derivative": {
                "source": "ANSM_COSMETOVIGILANCE",
                "risk": "CRITIQUE",
                "delay": 8.0
            },
            "modafinil_off_label": {
                "source": "ANSM_PHARMACOVIGILANCE",
                "risk": "CRITIQUE",
                "delay": 8.0
            },
            "melatonin_overdose": {
                "source": "ANSES_COMPLEMENTS",
                "risk": "ÉLEVÉ",
                "delay": 6.0
            },
            "falsified_detox_tea": {
                "source": "DGCCRF_ALLEGATIONS",
                "risk": "ÉLEVÉ",
                "delay": 6.0
            },
        }

    def audit_content_stream(
        self,
        text_transcript: str,
        detected_ingredients: List[str],
        current_time_hhmm: str
    ) -> Dict[str, Any]:
        """
        Analyse l'architecture sémantique et chronologique d'un flux promotionnel.

        :param text_transcript:       Transcription textuelle du contenu diffusé
        :param detected_ingredients:  Liste des composants ou substances détectés
        :param current_time_hhmm:     Heure locale au format 'HH:MM' (fenêtre de vulnérabilité nocturne)
        :return:                      Dictionnaire d'audit avec signal colorimétrique LQC
        """
        hour = int(current_time_hhmm.split(':')[0])
        nocturnal_vulnerability = (hour >= 22 or hour <= 4)

        max_delay  = 0.0
        alerts     = []
        risk_level = "FAIBLE"

        # Croisement avec les référentiels sanitaires officiels
        for ingredient in detected_ingredients:
            if ingredient in self.sanitary_blacklist:
                alert = self.sanitary_blacklist[ingredient]
                alerts.append(f"[{alert['source']}] Infraction détectée : {ingredient}")
                if alert['delay'] > max_delay:
                    max_delay  = alert['delay']
                if RISK_ORDER[alert['risk']]>RISK_ORDER[risk_level]:
                risk_level = alert['risk']   
        # Détection des déclencheurs persuasifs — architecture de l'urgence artificielle
        persuasion_triggers = [
            "je ne vous mens jamais",
            "dernières heures",
            "changement de vie",
            "méthode miracle",
            "compte à rebours"
        ]
        trigger_count = sum(
            1 for t in persuasion_triggers if t in text_transcript.lower()
        )

        # Amplification nocturne : la fatigue attentionnelle majore la vulnérabilité
        if nocturnal_vulnerability and trigger_count > 0:
            max_delay  = max(max_delay, 6.0)
            if risk_level == "FAIBLE":
                risk_level = "MODÉRÉ"

        # Déclenchement de l'interception active Sentinel-Influence
        if max_delay > 0.0:
            return {
                "status":                    "SENTINEL_ALERT_ACTIVE",
                "risk_level":                risk_level,
                "required_friction_seconds": max_delay,
                "alerts":                    alerts,
                "display_signal": (
                    "ROUGE (Alerte Sentinel : risque sanitaire critique)"
                    if risk_level == "CRITIQUE"
                    else "ORANGE (Alerte PSR : design persuasif détecté)"
                ),
            }

        return {
            "status":                    "ALLOW",
            "risk_level":                "FAIBLE",
            "required_friction_seconds": 0.0,
            "alerts":                    [],
            "display_signal":            "VERT (LQC Validé : Interstice préservé)",
        }
