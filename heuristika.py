import tabela


def evaluiraj_stanje(tabla_obj, igrac):
    pobednik = tabla_obj.proveri_pobednika()
    if pobednik == igrac:
        return 10000
    elif pobednik is not None:
        return -10000

    matrica = tabla_obj.get_matrica()
    velicina = tabla_obj.velicina

    broj_belih = 0
    broj_crnih = 0

    for red in range(velicina):
        for kol in range(velicina):
            if matrica[red][kol] == tabela.Tabla.BELO:
                broj_belih += 1
            elif matrica[red][kol] == tabela.Tabla.CRNO:
                broj_crnih += 1

    razlika_figura = broj_belih - broj_crnih

    napredovanje_beli = 0
    napredovanje_crni = 0

    for red in range(velicina):
        for kol in range(velicina):
            if matrica[red][kol] == tabela.Tabla.BELO:
                napredovanje_beli += red
            elif matrica[red][kol] == tabela.Tabla.CRNO:
                napredovanje_crni += (velicina - 1 - red)

    razlika_napredovanje = napredovanje_beli - napredovanje_crni

    napadi_beli = prebroj_potencijalne_napade(tabla_obj, tabela.Tabla.BELO)
    napadi_crni = prebroj_potencijalne_napade(tabla_obj, tabela.Tabla.CRNO)
    razlika_napadi = napadi_beli - napadi_crni

    opasnost_beli = prebroj_figure_u_opasnosti_rekurzivno(tabla_obj, tabela.Tabla.BELO, 0, 0)
    opasnost_crni = prebroj_figure_u_opasnosti_rekurzivno(tabla_obj, tabela.Tabla.CRNO, 0, 0)
    razlika_opasnost = opasnost_crni - opasnost_beli

    centar_beli = prebroj_figure_u_centru_rekurzivno(tabla_obj, tabela.Tabla.BELO, 0, 0)
    centar_crni = prebroj_figure_u_centru_rekurzivno(tabla_obj, tabela.Tabla.CRNO, 0, 0)
    razlika_centar = centar_beli - centar_crni

    tezina_figure = 100.0
    tezina_napredovanje = 10.0
    tezina_napadi = 5.0
    tezina_opasnost = 20.0
    tezina_centar = 3.0

    vrednost = (tezina_figure * razlika_figura +
                tezina_napredovanje * razlika_napredovanje +
                tezina_napadi * razlika_napadi +
                tezina_opasnost * razlika_opasnost +
                tezina_centar * razlika_centar)

    if igrac == tabela.Tabla.BELO:
        return vrednost
    else:
        return -vrednost


def prebroj_potencijalne_napade(tabla_obj, igrac):
    original_igrac = tabla_obj.get_na_potezu()
    tabla_obj.set_na_potezu(igrac)
    potezi = tabla_obj.generisi_poteze()
    napadi = sum(1 for potez in potezi if potez.get_uzima())
    tabla_obj.set_na_potezu(original_igrac)
    return napadi


def prebroj_figure_u_opasnosti_rekurzivno(tabla_obj, igrac, red, kol):
    matrica = tabla_obj.get_matrica()
    velicina = tabla_obj.velicina

    if red >= velicina:
        return 0

    if kol >= velicina:
        return prebroj_figure_u_opasnosti_rekurzivno(tabla_obj, igrac, red + 1, 0)

    figure_u_opasnosti = 0

    if matrica[red][kol] == igrac:
        protivnik = tabela.Tabla.CRNO if igrac == tabela.Tabla.BELO else tabela.Tabla.BELO
        if je_figura_u_opasnosti(matrica, red, kol, velicina, protivnik):
            figure_u_opasnosti += 1

    return figure_u_opasnosti + prebroj_figure_u_opasnosti_rekurzivno(tabla_obj, igrac, red, kol + 1)


def je_figura_u_opasnosti(matrica, red, kol, velicina, protivnik):
    for dkol in [-1, 1]:
        napadni_red = red
        napadni_kol = kol + dkol

        if protivnik == tabela.Tabla.BELO:
            napadni_red = red - 1
        else:
            napadni_red = red + 1

        if 0 <= napadni_red < velicina and 0 <= napadni_kol < velicina:
            if matrica[napadni_red][napadni_kol] == protivnik:
                return True

    return False


def prebroj_figure_u_centru_rekurzivno(tabla_obj, igrac, red, kol):
    matrica = tabla_obj.get_matrica()
    velicina = tabla_obj.velicina

    if red >= velicina:
        return 0

    if kol >= velicina:
        return prebroj_figure_u_centru_rekurzivno(tabla_obj, igrac, red + 1, 0)

    figure_u_centru = 0
    centar_start = velicina // 2 - 1
    centar_end = velicina // 2 + 1

    if matrica[red][kol] == igrac:
        if centar_start <= red <= centar_end and centar_start <= kol <= centar_end:
            figure_u_centru += 1

    return figure_u_centru + prebroj_figure_u_centru_rekurzivno(tabla_obj, igrac, red, kol + 1)