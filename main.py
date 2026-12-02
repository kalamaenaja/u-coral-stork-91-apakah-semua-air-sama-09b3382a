"""One-line entry for make.fun's "Apakah semua air sama?" bounty.

The joke works by pretending to agree — "semua air sama" — then
immediately breaking that sameness into three waters people treat
completely differently: tap water nobody trusts, bottled water
everybody pays for, and tears, which cost nothing yet are the most
valuable of the three. Same liquid, three different fates.
"""

LINE = "Semua air sama, cuma nasibnya beda: air keran dicurigai, air mineral dihargai, air mata tak ternilai."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
