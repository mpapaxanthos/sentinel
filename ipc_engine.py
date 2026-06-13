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
# CORE MODULE 04: IPC-ENGINE (Cognitive Palatability Index)
# Indice de Palatalité Cognitive — Mesure unifiée du Bliss Point industriel
# SYSTEM SPECIFICATION - RESEARCH GRADE
# NOTE : Hypothèse de recherche — validation expérimentale en cours
# ==============================================================================
# Software Core Implementation - Copyright (c) 2026 Dr Michalakis Papaxanthos
# MIT License (see standard terms)
#
# INDUSTRIAL PROPERTY NOTICE:
# While this specific Python implementation is open-source under the MIT License,
# the underlying conceptual frameworks, metrics, and terminology are protected
# trademarks registered or pending registration with INPI (France):
# - Trademark "Indice de palatalité cognitive" : Application No. 5268178 (2026-06-13)
#   Classes 41 (éducation/recherche) + 42 (services technologiques/scientifiques)
# - Trademark "label de qualité cognitive (LQC)" : Application No. 5261611 (2026-05-25)
# - Trademark "protocole PSR"                    : Application No. 5261968 (2026-05-26)
# ==============================================================================

from typing import Dict, Any, List


class CognitivePalatabilityEngine:
    """
    Moteur de calcul de l'Indice de Palatalité Cognitive (IPC).

    ACRONYME SPECIFICATION :
    IPC = Indice de Palatalité Cognitive.

    FONCTION :
    Évalue le degré d'ingénierie du Bliss Point d'un produit alimentaire.
    Quantifie l'oblitération des signaux biologiques de satiété et de jugement
    induite par la synergie Sucre / Sel / Gras et les additifs ultra-transformés.

    PRINCIPE FONDATEUR :
    Le Bliss Point industriel (dosage exact calibré pour éliminer la satiété)
    partage la même architecture neurobiologique que la relance journalistique
    binaire ou la punchline politique : tous suppriment l'intervalle où la
    conscience émerge.
                                    — La Veille des Anges, Ch. IX

    STATUT : Hypothèse de recherche — validation expérimentale en cours.
    L'infrastructure universitaire et la thèse d'Agathe Mercier évoquées dans
    le récit relèvent du tissu romanesque. Cet algorithme constitue en revanche
    un dispositif logiciel réel, conçu pour quantifier l'oblitération des signaux
    de satiété et de jugement induits par l'ingénierie sensorielle.
    """

    ULTRA_PROCESSED_MARKERS = [
        "sirop de glucose",
        "exhausteur de goût",
        "arôme synthétique",
        "huile palmiste",
        "sucre inverti",
        "bliss_point_calibrated",
    ]

    def calculate_palatability_index(
        self,
        product_metadata: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Calcule l'Indice de Palatalité Cognitive (IPC) sur une échelle 0.0 — 100.0.

        :param product_metadata: Dictionnaire de métadonnées du produit :
            - mastication_effort_index (float 0.0-1.0) : effort sensoriel mécanique requis
            - high_glycemic_sugar (bool)               : présence de sucres à index glycémique élevé
            - high_sodium (bool)                       : teneur en sodium supérieure aux seuils OMS
            - saturated_fat_density (bool)             : densité en graisses saturées excessive
            - components_list (List[str])              : liste des composants et additifs
        :return: Dictionnaire IPC avec score, action système, signal LQC et anomalies
        """
        score   = 10.0  # Score de base — produit neutre non transformé
        details = []

        # — AXE 1 : Effort mécanique sensoriel —
        # Un faible effort de mastication supprime le signal de satiété mécano-récepteur
        effort = product_metadata.get("mastication_effort_index", 1.0)
        if effort < 0.4:
            score += 30.0 * (1.0 - effort)
            details.append("LISSAGE : suppression de l'effort sensoriel mécanique détectée")

        # — AXE 2 : Synergie chimique — Triangle Sucre / Sel / Gras —
        # La conjonction de deux ou trois axes du triangle constitue le Bliss Point
        n = sum([
            product_metadata.get("high_glycemic_sugar",   False),
            product_metadata.get("high_sodium",           False),
            product_metadata.get("saturated_fat_density", False),
        ])
        if n >= 2:
            score += 25.0 * (n / 3.0)
            details.append(f"BLISS_POINT_SYNERGY : triangle activé au niveau {n}/3")

        # — AXE 3 : Additifs ultra-transformés —
        # Chaque additif détecté contribue à l'érosion de l'intervalle de satiété
        components = product_metadata.get("components_list", [])
        detected   = [
            m for m in components
            if m.lower() in self.ULTRA_PROCESSED_MARKERS
        ]
        if detected:
            score += min(35.0, len(detected) * 10.0)
            details.append(
                f"ULTRA_PROCESSED : {len(detected)} additif(s) à ingénierie sensorielle détecté(s)"
            )

        # Normalisation stricte sur l'échelle [0.0 — 100.0]
        ipc = min(100.0, max(0.0, score))

        # Déclenchement du signal LQC selon le seuil IPC atteint
        if ipc > 70.0:
            action = "FORCE_PREFRONTAL_LATENCY_ALERT"
            signal = "ROUGE — Alerte Bliss Point : satiété érodée, intervalle supprimé"
            delay  = 8.0
        elif ipc > 40.0:
            action = "PASSIVE_WARNING"
            signal = "ORANGE — Vigilance : produit à faible coût cognitif, satiété fragilisée"
            delay  = 4.0
        else:
            action = "ALLOW"
            signal = "VERT (LQC Validé) — Complexité et relief sensoriel préservés"
            delay  = 0.0

        return {
            "ipc_score":                  round(ipc, 2),
            "system_action":              action,
            "display_signal":             signal,
            "required_attention_seconds": delay,
            "anomalies":                  details,
        }
