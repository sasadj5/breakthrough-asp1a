import tabela
import heuristika
import time


class CvorStabla:
    def __init__(self, potez, vrednost):
        self.potez = potez
        self.vrednost = vrednost
        self.levo = None
        self.desno = None


class StabloPoteza:
    def __init__(self):
        self.koren = None

    def dodaj(self, potez, vrednost):
        if self.koren is None:
            self.koren = CvorStabla(potez, vrednost)
        else:
            self._dodaj_rekurzivno(self.koren, potez, vrednost)

    def _dodaj_rekurzivno(self, cvor, potez, vrednost):
        if vrednost > cvor.vrednost:
            if cvor.levo is None:
                cvor.levo = CvorStabla(potez, vrednost)
            else:
                self._dodaj_rekurzivno(cvor.levo, potez, vrednost)
        else:
            if cvor.desno is None:
                cvor.desno = CvorStabla(potez, vrednost)
            else:
                self._dodaj_rekurzivno(cvor.desno, potez, vrednost)

    def uzmi_najbolje_poteze(self, broj=10):
        potezi = []
        self._inorder_traversal(self.koren, potezi)
        return potezi[:broj]

    def _inorder_traversal(self, cvor, potezi):
        if cvor is None:
            return
        self._inorder_traversal(cvor.levo, potezi)
        potezi.append(cvor.potez)
        self._inorder_traversal(cvor.desno, potezi)


def minimax_sa_alfa_beta(tabla_obj, dubina, alfa, beta, max_igrac, igrac, pocetno_vreme=None,
                         vremensko_ogranicenje=None):
    if pocetno_vreme and vremensko_ogranicenje:
        if time.time() - pocetno_vreme > vremensko_ogranicenje:
            raise TimeoutError("Vreme je isteklo")

    pobednik = tabla_obj.proveri_pobednika()
    if pobednik == igrac:
        return 10000, None
    elif pobednik is not None:
        return -10000, None

    if dubina == 0:
        return heuristika.evaluiraj_stanje(tabla_obj, igrac), None

    potezi = tabla_obj.generisi_poteze()
    #potezi = sortiraj_poteze_za_optimizaciju(potezi, tabla_obj)

    if not potezi:
        return heuristika.evaluiraj_stanje(tabla_obj, igrac), None

    najbolji_potez = potezi[0]

    if max_igrac:
        max_vrednost = float('-inf')

        for potez in potezi:
            if pocetno_vreme and vremensko_ogranicenje:
                if time.time() - pocetno_vreme > vremensko_ogranicenje:
                    raise TimeoutError("Vreme je isteklo")

            nova_tabla = tabla_obj.kopiraj()
            nova_tabla.odigraj_potez(potez)

            vrednost, _ = minimax_sa_alfa_beta(nova_tabla, dubina - 1, alfa, beta, False, igrac, pocetno_vreme,
                                               vremensko_ogranicenje)

            if vrednost > max_vrednost:
                max_vrednost = vrednost
                najbolji_potez = potez

            alfa = max(alfa, max_vrednost)
            if beta <= alfa:
                break

        return max_vrednost, najbolji_potez

    else:
        min_vrednost = float('inf')

        for potez in potezi:
            if pocetno_vreme and vremensko_ogranicenje:
                if time.time() - pocetno_vreme > vremensko_ogranicenje:
                    raise TimeoutError("Vreme je isteklo")

            nova_tabla = tabla_obj.kopiraj()
            nova_tabla.odigraj_potez(potez)

            vrednost, _ = minimax_sa_alfa_beta(nova_tabla, dubina - 1, alfa, beta, True, igrac, pocetno_vreme,
                                               vremensko_ogranicenje)

            if vrednost < min_vrednost:
                min_vrednost = vrednost
                najbolji_potez = potez

            beta = min(beta, min_vrednost)
            if beta <= alfa:
                break

        return min_vrednost, najbolji_potez


def sortiraj_poteze_za_optimizaciju(potezi, tabla_obj):
    stablo = StabloPoteza()

    for potez in potezi:
        nova_tabla = tabla_obj.kopiraj()
        nova_tabla.odigraj_potez(potez)
        vrednost = heuristika.evaluiraj_stanje(nova_tabla, tabla_obj.get_na_potezu())
        stablo.dodaj(potez, vrednost)

    return stablo.uzmi_najbolje_poteze(len(potezi))
