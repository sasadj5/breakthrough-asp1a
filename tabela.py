class Potez:
    def __init__(self, od_pozicija, do_pozicija, je_hvatanje=False):
        self.od_red, self.od_kol = od_pozicija
        self.do_red, self.do_kol = do_pozicija
        self.je_hvatanje = je_hvatanje

    def __str__(self):
        od_polje = chr(97 + self.od_kol) + str(self.od_red + 1)
        do_polje = chr(97 + self.do_kol) + str(self.do_red + 1)

        if self.je_hvatanje:
            return od_polje + "->" + do_polje + "*"
        else:
            return od_polje + "->" + do_polje

    def get_od(self):
        return (self.od_red, self.od_kol)

    def get_do(self):
        return (self.do_red, self.do_kol)

    def get_uzima(self):
        return self.je_hvatanje


class Tabla:
    PRAZNO = "_"
    BELO = "A"
    CRNO = "B"

    def __init__(self, velicina=8):
        self.velicina = velicina
        self.matrica = [[self.PRAZNO for _ in range(velicina)] for _ in range(velicina)]
        self.na_potezu = self.BELO
        self.prethodni_potez = None
        self.inicijalizuj_tablu()

    def inicijalizuj_tablu(self):
        for kol in range(self.velicina):
            self.matrica[0][kol] = self.BELO
            self.matrica[1][kol] = self.BELO

        for kol in range(self.velicina):
            self.matrica[self.velicina - 2][kol] = self.CRNO
            self.matrica[self.velicina - 1][kol] = self.CRNO

    def prikazi(self):
        print("   " + "  ".join([chr(97 + i) for i in range(self.velicina)]))

        for red in range(self.velicina - 1, -1, -1):
            print(str(red + 1) + " ", end="")
            for kol in range(self.velicina):
                polje = self.matrica[red][kol]

                if self.prethodni_potez:
                    od_red, od_kol = self.prethodni_potez.get_od()
                    do_red, do_kol = self.prethodni_potez.get_do()

                    if (red == od_red and kol == od_kol) or (red == do_red and kol == do_kol):
                        print("(" + polje + ")", end="")
                    else:
                        print(" " + polje + " ", end="")
                else:
                    print(" " + polje + " ", end="")
            print(" " + str(red + 1))

        print("   " + "  ".join([chr(97 + i) for i in range(self.velicina)]))

        if self.prethodni_potez:
            od_red, od_kol = self.prethodni_potez.get_od()
            do_red, do_kol = self.prethodni_potez.get_do()
            od_polje = chr(97 + od_kol) + str(od_red + 1)
            do_polje = chr(97 + do_kol) + str(do_red + 1)
            print("\nPrethodni potez: " + od_polje + " -> " + do_polje)

        if self.na_potezu == self.BELO:
            print("\nNa potezu: Beli")
        else:
            print("\nNa potezu: Crni")

    def je_u_granicama(self, red, kol):
        return 0 <= red < self.velicina and 0 <= kol < self.velicina

    def generisi_poteze(self):
        potezi = []

        if self.na_potezu == self.BELO:
            smer = 1
            protivnik = self.CRNO
        else:
            smer = -1
            protivnik = self.BELO

        for red in range(self.velicina):
            for kol in range(self.velicina):
                if self.matrica[red][kol] == self.na_potezu:
                    novi_red = red + smer

                    if self.je_u_granicama(novi_red, kol):
                        if self.matrica[novi_red][kol] == self.PRAZNO:
                            potezi.append(Potez((red, kol), (novi_red, kol), False))

                        for dkol in [-1, 1]:
                            novi_kol = kol + dkol
                            if self.je_u_granicama(novi_red, novi_kol):
                                if self.matrica[novi_red][novi_kol] == protivnik:
                                    potezi.append(Potez((red, kol), (novi_red, novi_kol), True))
                                elif self.matrica[novi_red][novi_kol] == self.PRAZNO:
                                    potezi.append(Potez((red, kol), (novi_red, novi_kol), False))

        return potezi

    def odigraj_potez(self, potez):
        self.prethodni_potez = potez
        od_red, od_kol = potez.get_od()
        do_red, do_kol = potez.get_do()

        self.matrica[do_red][do_kol] = self.matrica[od_red][od_kol]
        self.matrica[od_red][od_kol] = self.PRAZNO

        self.na_potezu = self.CRNO if self.na_potezu == self.BELO else self.BELO

    def proveri_pobednika(self):
        for kol in range(self.velicina):
            if self.matrica[self.velicina - 1][kol] == self.BELO:
                return self.BELO
            if self.matrica[0][kol] == self.CRNO:
                return self.CRNO

        potezi_beli = self.prebroj_poteze_za_igraca(self.BELO)
        potezi_crni = self.prebroj_poteze_za_igraca(self.CRNO)

        if potezi_beli == 0:
            return self.CRNO
        elif potezi_crni == 0:
            return self.BELO

        return None

    def prebroj_poteze_za_igraca(self, igrac):
        original_igrac = self.na_potezu
        self.na_potezu = igrac
        potezi = self.generisi_poteze()
        self.na_potezu = original_igrac
        return len(potezi)

    def kopiraj(self):
        nova_tabla = Tabla(self.velicina)
        nova_tabla.matrica = [red[:] for red in self.matrica]
        nova_tabla.na_potezu = self.na_potezu
        nova_tabla.prethodni_potez = self.prethodni_potez
        return nova_tabla

    def get_matrica(self):
        return self.matrica

    def get_na_potezu(self):
        return self.na_potezu

    def set_na_potezu(self, igrac):
        self.na_potezu = igrac