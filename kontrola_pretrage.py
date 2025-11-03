import time
import minimax
import hash_map


class KontrolaPretrage:
    def __init__(self, vremensko_ogranicenje=3.0):
        self.vremensko_ogranicenje = vremensko_ogranicenje
        self.transpozicija_tabela = hash_map.TranspozicijaTabela()
        self.minimalna_dubina = 2
        self.maksimalna_dubina = 20

    def iterativno_produbljivanje(self, tabla_obj, igrac):
        pocetno_vreme = time.time()
        najbolji_potez = None
        najbolja_vrednost = None
        dostignuta_dubina = 0

        print("Kompjuter razmišlja...")

        for dubina in range(self.minimalna_dubina, self.maksimalna_dubina + 1):

            trenutno_vreme = time.time()
            preostalo_vreme = self.vremensko_ogranicenje - (trenutno_vreme - pocetno_vreme)

            if preostalo_vreme < 0.2:
                break

            try:
                vrednost, potez = self._minimax_sa_transpozicijom(
                    tabla_obj, dubina, igrac, pocetno_vreme
                )

                if potez is not None:
                    najbolji_potez = potez
                    najbolja_vrednost = vrednost
                    dostignuta_dubina = dubina

                    if abs(vrednost) >= 9000:
                        break

            except TimeoutError:
                break

        if najbolji_potez is None:
            potezi = tabla_obj.generisi_poteze()
            if potezi:
                najbolji_potez = potezi[0]
                dostignuta_dubina = 0

        return najbolji_potez, najbolja_vrednost, dostignuta_dubina

    def _minimax_sa_transpozicijom(self, tabla_obj, dubina, igrac, pocetno_vreme):
        trenutno_vreme = time.time()

        if trenutno_vreme - pocetno_vreme > self.vremensko_ogranicenje:
            raise TimeoutError("Vreme je isteklo")

        vrednost, potez = self.transpozicija_tabela.nadji_stanje(
            tabla_obj, dubina, float('-inf'), float('inf')
        )

        if vrednost is not None:
            return vrednost, potez

        vrednost, potez = minimax.minimax_sa_alfa_beta(
            tabla_obj, dubina, float('-inf'), float('inf'), True, igrac, pocetno_vreme, self.vremensko_ogranicenje
        )

        tip_cvora = self.transpozicija_tabela.odredi_tip_cvora(
            vrednost, float('-inf'), float('inf')
        )
        self.transpozicija_tabela.dodaj_stanje(
            tabla_obj, dubina, vrednost, potez, tip_cvora
        )

        return vrednost, potez

    def postavi_vremensko_ogranicenje(self, sekunde):
        self.vremensko_ogranicenje = sekunde

    def postavi_dubine(self, min_dubina, max_dubina):
        self.minimalna_dubina = min_dubina
        self.maksimalna_dubina = max_dubina

    def ocisti_transpoziciju_tabelu(self):
        self.transpozicija_tabela.ocisti()

    def statistika(self):
        return self.transpozicija_tabela.statistika()