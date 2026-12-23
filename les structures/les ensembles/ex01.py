# les ensembles/ex01.py
service_A = {"P001", "P002", "P003", "P004", "P005"} 
service_B = {"P003", "P004", "P006", "P007"} 
# 1. afficher les patients du service A
print("Patients du service A:", service_A)
# 2. afficher les patients du service B
print("Patients du service B:", service_B)
# 3. identifier les patients suivis par les deux services
patients_communs = service_A.intersection(service_B)
# 4. identifier les patients suivis uniquement par le service A
patients_uniques_A = service_A.difference(service_B)
# 5. identifier les patients suivis uniquement par le service B
patients_uniques_B = service_B.difference(service_A)
print("Patients suivis uniquement par le service A:", patients_uniques_A)
print("Patients suivis uniquement par le service B:", patients_uniques_B)
# 6. identifier tous les patients suivis par les deux services par au moins un des deux services
patients_tous = service_A.union(service_B)
# 7. calculer le nombre total de patients distincts
nombre_total_patients = len(patients_tous)
print("Nombre total de patients distincts:", nombre_total_patients)