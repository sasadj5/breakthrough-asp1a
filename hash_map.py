import hashlib
import pickle


class TranspozicijaTabela:
    def __init__(self, max_velicina=10000):
        self.tabela = {}
        self.max_velicina = max_velicina
        self.broj_hitova = 0
        self.broj_missova = 0

    def generisi_hash(self, tabla_obj):
        stanje = {
            'matrica': tabla_obj.get_matrica(),
            'na_potezu': tabla_obj.get_na_potezu()
        }
        stanje_bytes = pickle.dumps(stanje)
        hash_obj = hashlib.md5(stanje_bytes)
        return hash_obj.hexdigest()

    def dodaj_stanje(self, tabla_obj, dubina, vrednost, potez, tip_cvora):
        hash_kljuc = self.generisi_hash(tabla_obj)

        if len(self.tabela) >= self.max_velicina:
            self._ocisti_tabelu()

        self.tabela[hash_kljuc] = {
            'dubina': dubina,
            'vrednost': vrednost,
            'potez': potez,
            'tip': tip_cvora
        }

    def nadji_stanje(self, tabla_obj, dubina, alfa, beta):
        hash_kljuc = self.generisi_hash(tabla_obj)

        if hash_kljuc in self.tabela:
            unos = self.tabela[hash_kljuc]
            self.broj_hitova += 1

            if unos['dubina'] >= dubina:
                vrednost = unos['vrednost']
                potez = unos['potez']
                tip = unos['tip']

                if tip == 'EXACT':
                    return vrednost, potez
                elif tip == 'ALPHA' and vrednost <= alfa:
                    return alfa, potez
                elif tip == 'BETA' and vrednost >= beta:
                    return beta, potez

        self.broj_missova += 1
        return None, None

    def _ocisti_tabelu(self):
        broj_za_uklanjanje = len(self.tabela) // 5
        kljucevi_za_uklanjanje = list(self.tabela.keys())[:broj_za_uklanjanje]

        for kljuc in kljucevi_za_uklanjanje:
            del self.tabela[kljuc]

    def odredi_tip_cvora(self, vrednost, alfa, beta):
        if vrednost <= alfa:
            return 'ALPHA'
        elif vrednost >= beta:
            return 'BETA'
        else:
            return 'EXACT'

    def statistika(self):
        ukupno = self.broj_hitova + self.broj_missova
        hit_rate = (self.broj_hitova / ukupno * 100) if ukupno > 0 else 0

        return {
            'hitova': self.broj_hitova,
            'missova': self.broj_missova,
            'ukupno': ukupno,
            'hit_rate': hit_rate,
            'velicina_tabele': len(self.tabela)
        }

    def ocisti(self):
        self.tabela.clear()
        self.broj_hitova = 0
        self.broj_missova = 0