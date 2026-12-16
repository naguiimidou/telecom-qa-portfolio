fichier_log = "network_events.log"

compteur_erreurs = 0
compteur_warnings = 0

print("--- DEBUT DE L'ANALYSE DES LOGS TELECOM ---\n")

with open(fichier_log, "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        ligne = ligne.strip()  # Enleve les espaces et sauts de ligne inutiles
        
        if "ERROR" in ligne or "CRITICAL" in ligne:
            compteur_erreurs += 1
            print(f"[ALERTE CRITIQUE] -> {ligne}")
            
        elif "WARNING" in ligne:
            compteur_warnings += 1
            print(f"[AVERTISSEMENT]   -> {ligne}")

print("\n--- BILAN DE VALIDATION ---")
print(f"Total Erreurs/Critiques : {compteur_erreurs}")
print(f"Total Warnings          : {compteur_warnings}")

if compteur_erreurs > 0:
    print("STATUT DU TEST : ECHEC (Anomalies critiques detectees)")
else:
    print("STATUT DU TEST : SUCCES")
