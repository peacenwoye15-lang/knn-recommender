import math

catalog_matrix = {
    "ITEM_ID_88": [0.20, 0.90, 0.85],
    "ITEM_ID_12": [0.85, 0.15, 0.90],
    "ITEM_ID_44": [0.25, 0.80, 0.75],
    "ITEM_ID_55": [0.60, 0.50, 0.65]
}

user_profile = [0.15, 0.85, 0.80]

K = 2

calculated_distance_matrix = []

print(">>> INITIALIZING VECTOR CALCULATION MATRIX ENGINE...")

for catalog_id, feature_array in catalog_matrix.items():

    squared_sum_accumulator = 0.0

    for vector_index in range(len(user_profile)):

        delta = (
            user_profile[vector_index]
            - feature_array[vector_index]
        )

        squared_sum_accumulator += delta * delta

    final_distance = math.sqrt(
        squared_sum_accumulator
    )

    calculated_distance_matrix.append(
        (catalog_id, final_distance)
    )

    print(
        f"-> Evaluated Profile Metric Distance "
        f"[{catalog_id}] -> Separation Score Value: "
        f"{final_distance:.4f}"
    )

    for i in range(len(calculated_distance_matrix)):
        for j in range(i + 1, len(calculated_distance_matrix)):

            if (
                calculated_distance_matrix[j][1]
                < calculated_distance_matrix[i][1]
            ):

                temp = calculated_distance_matrix[i]

                calculated_distance_matrix[i] = (
                    calculated_distance_matrix[j]
                )

                calculated_distance_matrix[j] = temp

nearest_neighbors = calculated_distance_matrix[:K]

print("\nExtracting Nearest Matching Neighbors...")
print("-" * 65)
print("RANK | PRODUCT SKU | DISTANCE")
print("-" * 65)

rank = 1

for product_id, distance in nearest_neighbors:

    confidence = (1 - distance) * 100

    print(
        f"{rank} | "
        f"{product_id} | "
        f"{distance:.4f} | "
        f"{confidence:.2f}%"
    )

    rank += 1

print("-" * 65)
print(
    f"Recommendation Pipeline Execution Success: "
    f"{K} items identified."
)