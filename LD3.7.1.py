import matplotlib.pyplot as plt

hg_lambda = [[404.7],
             [407.8],
             [433.9],
             [434.7],
             [435.8],
             [491.6],
             [496.2],
             [512.1],
             [546.1],
             [567.6],
             [577.0],
             [579.0],
             [607.3],
             [612.3],
             [623.4],
             [671.6],
             [690.7]]

hg_m = [[420],
        [484],
        [938],
        [952],
        [968],
        [1626],
        [1666],
        [1806],
        [2044],
        [2172],
        [2222],
        [2232],
        [2368],
        [2388],
        [2436],
        [2606],
        [2664]]

ne_krasas = ["sarkans", "gaiši sarkans", "oranžs", "dzeltens", "sarkans"]

ne_m = [[2500],
        [2398],
        [2388],
        [2264],
        [2450]]

x_hg = []
y_hg = []
for i in range(len(hg_lambda)):
    x_hg.append(hg_lambda[i][0])
    y_hg.append(hg_m[i][0])

plt.figure(1, figsize=(8, 5))
plt.plot(x_hg, y_hg, "o-", color="orange", label="Hg lampa")

krasu_karte = {
    "sarkans": "red",
    "gaiši sarkans": "lightcoral",
    "oranžs": "orange",
    "dzeltens": "gold",
}
nobides = [
    (-55, 22),
    (18, -36),
    (-62, 22),
    (12, -24),
    (36, -34),
]

for i in range(len(ne_m)):
    m_ne = ne_m[i][0]
    krasa = krasu_karte[ne_krasas[i]]

    lam_ne = None
    for j in range(len(y_hg) - 1):
        if y_hg[j] <= m_ne <= y_hg[j + 1]:
            lam_ne = x_hg[j] + (m_ne - y_hg[j]) / (y_hg[j + 1] - y_hg[j]) * (x_hg[j + 1] - x_hg[j])
            print(f"Ne {i+1} ({ne_krasas[i]}): m = {m_ne}° -> λ = {lam_ne:.1f} nm")
            break

    plt.axhline(
        y=m_ne,
        linestyle="--",
        color=krasa,
        label=f"Ne {i+1} ({ne_krasas[i]}): m = {m_ne}°, λ = {lam_ne:.1f} nm",
    )
    plt.plot(lam_ne, m_ne, "o", color=krasa, markeredgecolor="black", zorder=5)
    plt.annotate(
        f"{lam_ne:.1f} nm",
        xy=(lam_ne, m_ne),
        xytext=nobides[i],
        textcoords="offset points",
        fontsize=8,
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.8},
    )

plt.ylim(300, 2900)
plt.xlabel("λ, nm")
plt.ylabel("m, °")
plt.title("Graduēšanas līkne")
plt.grid(True)
plt.legend(loc="lower right")
plt.savefig("m_atkariba_no_lambda.png", dpi=150)
