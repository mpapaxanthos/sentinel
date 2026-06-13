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
# CORE MODULE 03: PSR-SONDAGE (Democratic Variance Normalizer)
# Correction du vote réflexe par l'indice de saturation médiatique
# SYSTEM SPECIFICATION - PRODUCTION STANDARD (COMPLIANT WITH 2026 REGULATIONS)
# ==============================================================================
# Software Core Implementation - Copyright (c) 2026 Dr Michalakis Papaxanthos
# MIT License (see standard terms)
#
# INDUSTRIAL PROPERTY NOTICE:
# While this specific Python implementation is open-source under the MIT License,
# the underlying conceptual frameworks, metrics, and terminology are protected
# trademarks registered with INPI (France):
# - Trademark "protocole PSR"                    : Application No. 5261968 (2026-05-26)
# - Trademark "score de décence attentionnelle"  : Application No. 5261972 (2026-05-26)
# - Trademark "label de qualité cognitive (LQC)" : Application No. 5261611 (2026-05-25)
# ==============================================================================

from typing import Dict


class PSRPollCorrectionEngine:
    """
    Moteur de correction démocratique du protocole PSR-Sondage.

    ACRONYME SPECIFICATION :
    PSR-Sondage = Prefrontal Shield Regulator appliqué à la variance démocratique.

    FONCTION :
    Recalcule les intentions de vote selon l'exposition médiatique des 72 heures
    précédant le scrutin. Distingue le vote-réflexe (produit par la saturation
    rhétorique des matinales) du vote-réflexion (produit par l'intervalle préservé).

    PRINCIPE FONDATEUR :
    « Un sondage qui prédit le réflexe est très précis.
      Un sondage qui prédit la réflexion est moins précis,
      mais il mesure quelque chose de plus réel. »
                                    — La Veille des Anges, Ch. VII
    """

    PSR_SATURATION_THRESHOLD = 70.0  # Seuil critique de saturation médiatique

    def calculate_corrected_intent(
        self,
        raw_percentage: float,
        candidate_profile: str,
        average_media_psr_score: float
    ) -> float:
        """
        Applique le coefficient de correction PSR aux intentions de vote brutes.

        :param raw_percentage:          Score brut du sondage (0.0 — 100.0)
        :param candidate_profile:       'PROTESTATAIRE' ou 'COMPLEXE'
                                        PROTESTATAIRE : bénéficie de la saturation émotionnelle
                                        COMPLEXE      : pénalisé par la saturation (message nuancé)
        :param average_media_psr_score: Score PSR moyen des médias consommés dans les 72h
                                        En dessous du seuil : intervalle préservé, pas de correction
        :return:                        Pourcentage corrigé (float)
        """
        # Sous le seuil de saturation : l'intervalle est préservé, aucune correction nécessaire
        if average_media_psr_score <= self.PSR_SATURATION_THRESHOLD:
            return raw_percentage

        # Intensité de la saturation : proportion de dépassement du seuil critique
        saturation_intensity = (
            (average_media_psr_score - self.PSR_SATURATION_THRESHOLD) / 100.0
        )

        # Application du facteur différentiel selon le profil du candidat
        if candidate_profile == "PROTESTATAIRE":
            # La saturation amplifie le vote protestataire (réflexe émotionnel)
            factor = 1.0 - (saturation_intensity * 1.5)
        elif candidate_profile == "COMPLEXE":
            # La saturation pénalise le message complexe (demande de l'intervalle)
            factor = 1.0 + (saturation_intensity * 1.2)
        else:
            factor = 1.0  # Profil non identifié : pas de correction

        return round(raw_percentage * factor, 2)

    def normalize_poll_results(
        self,
        corrected_results: Dict[str, float]
    ) -> Dict[str, float]:
        """
        Normalise les scores corrigés pour rétablir la base de 100 %.

        :param corrected_results: Dictionnaire {nom_candidat: score_corrigé}
        :return:                  Dictionnaire normalisé sur 100 %
        """
        total = sum(corrected_results.values())
        if total == 0:
            return corrected_results
        return {
            candidate: round((score / total) * 100.0, 2)
            for candidate, score in corrected_results.items()
        }
