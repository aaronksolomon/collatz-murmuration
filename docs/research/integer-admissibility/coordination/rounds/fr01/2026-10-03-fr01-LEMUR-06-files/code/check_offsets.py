u = 137_528_045_312
z = 80_448_749_305
u_minus = 65_470_613_321

assert (z * u_minus) % u == 1

rows = []
for j in list(range(-64, 0)) + list(range(1, 65)):
    d = (j * u_minus) % u
    cyclic_distance = min(d, u - d)
    rows.append((cyclic_distance, j, d))

assert len(rows) == 128
rows.sort()

grouped = {}
for distance, j, d in rows:
    grouped.setdefault(distance, []).append((j, d))

print("inverse_mod_u=1")
print("candidate_count=128")
minimum = min(grouped)
print(f"min_cyclic_distance={minimum}")
print("min_coefficients=" + ",".join(str(j) for j, _ in grouped[minimum]))
print("ten_smallest_distinct:")
for distance in sorted(grouped)[:10]:
    coeffs = ",".join(str(j) for j, _ in grouped[distance])
    print(f"{distance}: {coeffs}")
