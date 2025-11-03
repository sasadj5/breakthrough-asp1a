import tabela
import kontrola_pretrage


def prikazi_poteze(potezi):
    print("\nDostupnih poteza: " + str(len(potezi)))
    for i, potez in enumerate(potezi, 1):
        print(str(i) + ". " + str(potez))

def unesi_potez_korisnika(potezi):
    while True:
        try:
            unos = input("Izaberi potez: ").strip()

            if unos.lower() in ['q', 'quit', 'exit']:
                return None

            broj = int(unos)

            if 1 <= broj <= len(potezi):
                return potezi[broj - 1]
            else:
                print("Pogrešan broj poteza!")

        except ValueError:
            print("Unesi broj!")

def prikazi_rezultat(pobednik):
    print("\n" + "=" * 40)
    if pobednik == tabela.Tabla.BELO:
        print("POBEDIO JE BELI!")
    elif pobednik == tabela.Tabla.CRNO:
        print("POBEDIO JE CRNI!")
    print("=" * 40)

def igraj_partiju():
    print("BREAKTHROUGH IGRA")
    print("=" * 40)

    tabla_obj = tabela.Tabla(8)
    kontrola = kontrola_pretrage.KontrolaPretrage(3.0)

    while True:
        tabla_obj.prikazi()

        pobednik = tabla_obj.proveri_pobednika()
        if pobednik:
            prikazi_rezultat(pobednik)
            break

        if tabla_obj.get_na_potezu() == tabela.Tabla.BELO:
            potezi = tabla_obj.generisi_poteze()

            if not potezi:
                print("Beli nema poteza!")
                prikazi_rezultat(tabela.Tabla.CRNO)
                break

            prikazi_poteze(potezi)
            izabrani_potez = unesi_potez_korisnika(potezi)

            if izabrani_potez is None:
                print("Igra prekinuta.")
                break

            tabla_obj.odigraj_potez(izabrani_potez)

        else:
            najbolji_potez, vrednost, dubina = kontrola.iterativno_produbljivanje(
                tabla_obj, tabela.Tabla.CRNO
            )

            if najbolji_potez:
                tabla_obj.odigraj_potez(najbolji_potez)
                print("AI odigrao " + str(najbolji_potez) + " (depth=" + str(dubina) + ")")
            else:
                print("AI nije mogao da nađe potez!")
                prikazi_rezultat(tabela.Tabla.BELO)
                break

if __name__ == "__main__":
    igraj_partiju()