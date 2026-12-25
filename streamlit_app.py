"""Demo stranica za "Upravljanje sistemom" -- vodjena, staticna prica u 5 ekrana po korisnikovom dokumentu
„ŠTA radi.docx“ (2026-10-12): ŠTA radi? · GDE se koristi? · KAKO se koristi? · KADA se koristi? · ZAŠTO KAIZA?
Bez slika u tekstu, osim seme sistema sa povratnom vezom (KADA) -- korisnik 2026-10-12. Prikazi se preuzimaju
kao KLIKABILNI samostalni HTML fajlovi iz kopije pogona u TEST rezimu (simulirani sat), svaki posebno; u Pretpodeli
se operacije mogu pomerati. Normiranje = kartica Normiranje panela sa istim Python kodom alata u pregledacu
(Pyodide), vidi _izvor_novi_demo/napravi_normiranje_html.py. GDE = telefon poslovodje (stranica /tablet) i Podela
rada fabrike (Komoda, Orman) u jednoj stranici, povezani zajednickim stanjem, pogonski sat (od 28.11.2026
_izvor_novi_demo/napravi_gde_fabrika_html.py; ranije krojacnica, napravi_gde_html.py). ZASTO = telefon poslovodje i
telefon menadzera sa zamenikom (_izvor_novi_demo/napravi_odluke_html.py). KOLIKO (2026-12-03) = rezerva kapaciteta,
racunica sa udelom prekovremenog rada posetioca. Poslednji ekran je poziv „Test u proizvodnji“ sa kontaktom. Prethodne verzije (lokalno): streamlit_app_5_ekrana.py, streamlit_app_12_koraka.py."""
import os
import streamlit as st

st.set_page_config(page_title='Upravljanje sistemom -- demo', layout='wide')

# Tonirana podloga cele stranice (korisnik 2026-10-26): providan sloj iste pastelne plave preko boje teme -- radi u
# svetloj i tamnoj temi; jacina = poslednji broj (0-1). Od 2026-11-15 podloga je kraljevski plava (.streamlit/
# config.toml, backgroundColor), pa je ton 0 -- cista boja teme.
TON_PODLOGE = 0
st.markdown(f"""
<style>
.stApp, [data-testid="stHeader"] {{
    background-image: linear-gradient(rgba(170, 205, 235, {TON_PODLOGE}), rgba(170, 205, 235, {TON_PODLOGE}));
}}
</style>
""", unsafe_allow_html=True)

# Demo je javan, bez lozinke (korisnik 2026-11-03); ranija provera lozinke (st.secrets) je uklonjena.

NOVI_DIR = os.path.join(os.path.dirname(__file__), 'assets', 'novi')

# Providna podloga centralnog teksta i dugmad Nazad/Napred (korisnik 2026-10-13; pastelna). Na kraljevski plavoj
# podlozi (2026-11-15) tamnoplavi providni ton -- beli tekst na svetlom okviru ne bi bio citljiv.
st.markdown("""
<style>
.st-key-tekst_osnova {
    background: rgba(0, 20, 70, 0.30);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
}
.st-key-nazad button, .st-key-napred button {
    background: rgba(0, 20, 70, 0.30);
    border: 1px solid rgba(255, 255, 255, 0.35);
}
.st-key-nazad button:hover, .st-key-napred button:hover {
    background: rgba(0, 20, 70, 0.45);
}
/* kraljevski plava podloga (2026-11-15): sitan tekst pun beo (providan beo je ispod 4,5:1), link svetao i podvucen */
[data-testid="stCaptionContainer"] { opacity: 1; }
.st-key-tekst_osnova a, .st-key-tekst_osnova a:visited { color: #DCE8FF; text-decoration: underline; }
/* zaglavlje, varijanta C (korisnik 2026-11-19): ljudi sitna slova preskacu -- kljucne reci krupno, ciljna grupa
   srednje, poruka u okviru istog tona kao centralni tekst */
.kaiza-podnaslov { font-size: clamp(1.4rem, 3.2vw, 2.1rem); font-weight: 600; line-height: 1.25; margin-top: -0.5rem; }
.kaiza-ciljna { font-size: clamp(1.05rem, 1.8vw, 1.25rem); margin-top: 0.3rem; }
.kaiza-poruka { display: inline-block; margin: 1rem 0 0.4rem; padding: 0.65rem 1.1rem; font-size: clamp(1rem, 1.7vw, 1.2rem);
    background: rgba(0, 20, 70, 0.30); border: 1px solid rgba(255, 255, 255, 0.35); border-radius: 10px; }
</style>
""", unsafe_allow_html=True)


def slika(ime: str, opis: str | None = None, kolona=None, sirina: int | None = None) -> None:
    """Slika iz assets/novi; bez sirine -- preko cele kolone."""
    cilj = kolona if kolona is not None else st
    put = os.path.join(NOVI_DIR, ime + '.png')
    if sirina:
        cilj.image(put, caption=opis, width=sirina)
        return
    try:
        cilj.image(put, caption=opis, width='stretch')
    except Exception:
        cilj.image(put, caption=opis, use_container_width=True)


def preuzmi(naziv: str, oznaka: str, kolona=None) -> None:
    """Dugme za preuzimanje fajla iz assets/novi (HTML prikaz ili slika)."""
    cilj = kolona if kolona is not None else st
    mime = 'text/html' if naziv.endswith('.html') else 'image/png'
    with open(os.path.join(NOVI_DIR, naziv), 'rb') as f:
        cilj.download_button(oznaka, f.read(), file_name=naziv, mime=mime, key='dl_' + naziv)


def napomena_klik(kolona=None) -> None:
    cilj = kolona if kolona is not None else st
    cilj.caption('Preuzeti fajl se otvara u pregledaču, bez instalacije. Prikaz je klikabilan: dani i smene, '
                 'a u Pretpodeli „Premesti operaciju“ pa prevucite operaciju mišem.')


def kontakt() -> None:
    st.markdown('    **Dr Milan R. VUKIĆEVIĆ, dipl. inž.**')
    st.markdown('    **062/978-0-976**')
    st.markdown('    **milan.vukicevic@kaiza.rs**')


if 'korak' not in st.session_state:
    st.session_state.korak = 0

KORACI = ['ŠTA radi?', 'GDE se koristi?', 'KAKO se koristi?', 'KADA se koristi?', 'ZAŠTO KAIZA?',
          'KOLIKO vremena radna mesta zaista rade?', 'Test u proizvodnji']

st.title('KAIZA')
st.markdown('<div class="kaiza-podnaslov">Odlučivanje na daljinu i upravljanje proizvodnjom</div>'
            '<div class="kaiza-ciljna">Sistem za mikro, mala i srednja preduzeća</div>'
            '<div class="kaiza-poruka">📱 Menadžer odlučuje sa bilo kog mesta — zamenik vodi rutinu po mandatu.</div>',
            unsafe_allow_html=True)
korak = st.session_state.korak
st.progress(korak / (len(KORACI) - 1))
st.markdown(f'**{korak + 1} od {len(KORACI)} — {KORACI[korak]}**')
st.divider()

# Tekst ide SAMO u levu polovinu strane, levo poravnat (korisnikov zahtev); ispod teksta dugmad za preuzimanje.
tekst_kolona, _prazno = st.columns([1, 1])
tekst = tekst_kolona.container(key='tekst_osnova')

if korak == 0:
    with tekst:
        st.header('ŠTA radi?')
        st.markdown("""
KAIZA, na ovom nivou razvoja, rešava problem razmeštanja procesa u vremenu, odnosno određivanja početka i završetka 
posla pri različitim konceptima proizvodnje. Podržava push i pull koncept proizvodnje kod izrade osnovnog i dopunskog 
plana, kao i njihovu kombinaciju u istom planu. Vodi računa o tehnologiji, konsolidaciji pripremno-završnog vremena 
kod grupne tehnologije, optimizaciji unutrašnjeg transporta, kao i o organizaciji višemašinskog rada. Da bi većinu ovih
ciljeva realizovao, KAIZA ima ugrađenu funkciju pomeranja operacija u vremenu u okviru radnog mesta. Takođe,
uključena je i funkcija propagacije operacija zbog tehnoloških veza ili zato što operacije slede iza pomerenih operacija.
""")
    preuzmi('pretpodela_rada.html', '↗ Pretpodela rada (ponedeljak 30.11.)')
    napomena_klik()

elif korak == 1:
    with tekst:
        st.header('GDE se koristi?')
        st.markdown("""
KAIZA u preduzeću povezuje mesto izvršenja procesa, pogon, i mesto donošenja odluka, kancelariju. Protok
informacija je direktan, bez posrednika i šuma na vezama. Nalozi za rad idu od menadžera prema
poslovođi/radniku u pogonu, a on pomoću tableta/telefona šalje informaciju o napretku procesa rada ili
poremećajima u procesu. Da bi u nekom narednom periodu moglo da se pređe na predikciju poremećaja, predviđeno je
evidentiranje konteksta poremećaja. Znači, ne samo trajanja, nego i uzroka i posledica poremećaja i preduzetih
mera. To omogućava praćenje kretanja pokazatelja Ukupne efikasnosti opreme — OEE (Overall Equipment
Effectiveness).
""")
    preuzmi('pogon_i_kancelarija.html', '↗ Telefon poslovođe i Podela rada na radna mesta')
    st.caption('Otvara se u pregledaču, bez instalacije: levo telefon poslovođe, desno Podela rada menadžera, '
               'povezani kao u pogonu — T1 na Podeli se odmah vidi na telefonu, a T2–T5 i poremećaji sa telefona '
               'na Podeli.')

elif korak == 2:
    with tekst:
        st.header('KAKO se koristi?')
        st.markdown("""
KAIZA je vizuelna interpretacija razmeštaja procesa u vremenu u jednom pogonu. Za razliku od drugih aplikacija
koje su zasnovane na dokumentima, KAIZA kombinuje dominantan vizuelni prikaz i neophodnu dokumentaciju. Prvo,
daje Grubi plan koji omogućava, pri ugovaranju posla, brzu proveru raspoloživih kapaciteta za realizaciju u
roku. Fini plan, koji detaljno definiše razmeštaj svih operacija plana, osnovnog i dopunskog, u planskom
periodu. Pretpodelu rada po radnim danama i smenama sa opcijom pomeranja operacija i praćenja propagacije zbog
nastalih pomeranja operacija. Grubi plan, Fini plan i Pretpodela rada su statički prikaz procesa. Podela rada na
radna mesta, i sa njom povezan tablet poslovođe/radnika, čine dinamički prikaz procesa. Oni registruju početak i
završetak svih događaja i poremećaja i na osnovu toga stvarni početak i kraj rada na operacijama i proizvodu.
""")
    k1, k2, k3, k4, _ = st.columns([1, 1, 1, 1.4, 1.6])
    preuzmi('grubi_plan.html', '↗ Grubi plan', k1)
    preuzmi('fini_plan.html', '↗ Fini plan', k2)
    preuzmi('pretpodela_rada.html', '↗ Pretpodela rada', k3)
    preuzmi('podela_rada_rm.html', '↗ Podela rada na radna mesta', k4)
    napomena_klik()

elif korak == 3:
    with tekst:
        st.header('KADA se koristi?')
        st.markdown("""
KAIZA je neophodan kada dinamičnost sistema postane ograničavajući faktor daljeg razvoja preduzeća. Ne postoje
istraživanja tačke preloma, ali neka iskustva ljudi u proizvodnji kažu da se to kreće 10+ zaposlenih i da zavisi
od vrste proizvodnje. Za sisteme sa visokom dinamičnošću procesa od presudne važnosti je to da KAIZA radi u
realnom vremenu. Upravlja proizvodnjom u zatvorenoj petlji: odstupanje od plana u toku smene pokreće odluku, a odluka
se vraća u pogon i plan. Ovo je prikazano na crtežu.
""")
    slika('kada_povratna_veza', 'Sistem sa povratnom vezom')

elif korak == 4:
    with tekst:
        st.header('ZAŠTO KAIZA?')
        # iskustvo korisnika iz testa sistema (2026-11-19): bez zamenika praćenje zauzima celu smenu
        st.markdown("""
Zato što menadžera oslobađa vezanosti za ekran i kancelariju. U testu sistema, prva tri dana, dok nije bilo
zamenika menadžera sa definisanim mandatom, praćenje izvršenja bilo je izuzetno naporno i nije ostavljalo ni
trenutak slobodnog vremena za bilo koju drugu aktivnost. U mikro, malim i srednjim preduzećima nije realno
očekivati da menadžer, koji ima mnogo drugih obaveza, osam sati sedi pred ekranom. Sa zamenikom,
koji rutinske odluke donosi u granicama mandata, i sa odlučivanjem preko telefona, menadžer se uključuje samo kad
je potrebna njegova odluka — u pogonu, van kruga preduzeća ili dok obavlja druge poslove. To je potpuno druga
dimenzija rada i to sistem KAIZA čini prihvatljivim za mikro, mala i srednja preduzeća.
""")
        # klikabilan prikaz telefona poslovodje i menadzera (korisnik 2026-11-28; _izvor_novi_demo/napravi_odluke_html.py)
        preuzmi('odlucivanje_na_daljinu.html', '↗ Telefon poslovođe i telefon menadžera')
        st.caption('Otvara se u pregledaču, bez instalacije: zamenik daje T1 i sitan kvar zatvara po mandatu, '
                   'poslovođa šalje T2–T5 i prijavljuje poremećaj, a menadžer na telefonu sve vidi i uključuje se '
                   'samo kad nešto prelazi mandat.')
        # replaniranje dopunskog posla (korisnik 2026-12-25; kaiza_sajt/nacrt_replaniranje/napravi_replaniranje.py)
        st.markdown("""
Zato što dopunski posao uklapa u postojeći plan bez pomeranja već ugovorenih poslova. Kada se planira unapred,
posao koji stigne u toku perioda može da izađe iz perioda, iako na radnim mestima postoji slobodno vreme. KAIZA
tada njegove operacije raspoređuje unazad, od kraja perioda, u slobodno vreme između operacija koje ostaju na svom
mestu. Ako posao ni tada ne staje, sistem pokazuje koliko minuta nedostaje, a odluku donosi menadžer.
""")
        preuzmi('replaniranje.html', '↗ Replaniranje operacija')
        st.caption('Otvara se u pregledaču, bez instalacije: položaj operacija pre i posle replaniranja, i koraci '
                   'između njih.')
        st.markdown("""
Zato što složen posao planiranja i upravljanja sistemom čini vizuelnim i lako razumljivim. Zato što
kombinujući metode organizacije i upravljanja sistemima sa matematičkim metodama, obezbeđuje visoku tačnost
dobijenih izlaznih informacija i odluka u skladu sa njima u meri koliko su tačni ulazni podaci. Najranjiviji deo
upravljanja sistemom je vreme izrade tehnološke operacije. Danas, kada je prekidna proizvodnja preovladavajući
sistem proizvodnje, dominantan je stav da je to nepotreban podatak. Logika kaže da to znači da ni upravljanje
sistemom nije potrebno i da vreme kao resurs nema vrednost u kalkulacijama. Ali, realnost pokazuje drugačiju
situaciju. Nemar prema tom resursu rezultirao je, prema istraživanjima, sa 15%-20% korišćenja kapaciteta i
enormno visokim troškovima proizvodnje. KAIZA taj problem rešava kombinacijom standardnih zahvata i MTM-2
metode. Moguć je izbor između dve opcije. Simulaciona metoda, brža i manje tačna i izvorna, sa pojedinačnim
definisanjem kriterijuma kod svakog pokreta. Sporija, ali i tačnija.
""")
    preuzmi('normiranje.html', '↗ Normiranje')
    st.caption('Isti ekran i isti proračun kao u sistemu: izvorni postupak (MTM-2), simulacija i dokument normiranih '
               'operacija. Pri otvaranju je potrebna internet veza; prvo učitavanje traje 10–30 sekundi. Upisi '
               'ostaju dok je stranica otvorena.')

elif korak == 5:
    # rezerva kapaciteta (korisnik 2026-12-03): korišćenje kapaciteta = rezultat dugogodišnjih merenja; efekat svako
    # prepoznaje po samo njemu poznatom udelu prekovremenog rada -- klizač bez natpisa (korisnik 03.12.), ništa se ne čuva
    with tekst:
        st.header('KOLIKO vremena radna mesta zaista rade?')
        st.markdown("""
Metoda trenutnih zapažanja, kojom autor sistema KAIZA meri od 1981. godine, i više od hiljadu istraživanja
njegovih studenata u preduzećima pokazuju isto: u prekidnoj proizvodnji radna mesta operativno rade
**15–20 % radnog vremena**. Ostatak odlazi na transport, pripremu, kontrolu, čekanje materijala i naloga,
zastoje i vreme bez posla. To je posledica organizacije koja ne vidi gde se vreme gubi.

Istovremeno, mnoga preduzeća su plaćala prekovremeni rad da bi narudžbinu završila do roka. Zakon o radu
dozvoljava do 8 sati nedeljno po zaposlenom — petinu redovnog radnog vremena. Deo proizvodnje se tada izvršavao
posle smene, sa uvećanim troškovima, pa u redovnom vremenu radna mesta su radila još manje od izmerenog: uz
prekovremeni rad blizu zakonske granice, oko **12–16 %**.

Pomoću klizača možete da vidite kako promena udela prekovremenog rada utiče na kretanje operativnog vremena.
""")
        ot = st.slider('Udeo prekovremenog rada, u % redovnog radnog vremena', 0, 20, 10, key='ot_udeo',
                       label_visibility='collapsed', help='Zakonska granica je 8 sati nedeljno od 40, tj. 20 %. Broj se nigde ne čuva.')
        dole, gore = 15 / (1 + ot / 100), 20 / (1 + ot / 100)
        f = lambda v: f'{v:.1f}'.replace('.', ',')
        st.markdown(f"""
- Udeo operativnog vremena u redovnom radnom vremenu: **{f(dole)}–{f(gore)} %**
- Jedan procentni poen više: **{f(100 / gore)}–{f(100 / dole)} % više proizvodnje** sa istim ljudima i mašinama
""")
        # sopstveni brojevi posetioca (korisnik 2026-12-03, ispravka: prekovremeni rad, ne škart): granice udela u smeni i
        # prekovremeni rad kod njega; isto objašnjenje kao kod klizača; ništa se ne čuva
        st.markdown('Unesite granice udela operativnog vremena u smeni i prekovremeni rad kod Vas i izračunajte efekat.')
        u1, u2, u3 = st.columns(3)
        d_s = u1.number_input('Donja granica, %', 1.0, 100.0, 15.0, 0.5, format='%g', key='udeo_dole')
        g_s = u2.number_input('Gornja granica, %', 1.0, 100.0, 20.0, 0.5, format='%g', key='udeo_gore')
        ot2 = u3.number_input('Prekovremeni rad, %', 0.0, 20.0, 10.0, 0.5, format='%g', key='ot_vas',
                              help='U % redovnog radnog vremena; zakonska granica je 20 %.')
        d_s, g_s = min(d_s, g_s), max(d_s, g_s)
        d_r, g_r = d_s / (1 + ot2 / 100), g_s / (1 + ot2 / 100)
        st.markdown(f"""
- Udeo operativnog vremena u redovnom radnom vremenu: **{f(d_r)}–{f(g_r)} %**
- Jedan procentni poen više: **{f(100 / g_r)}–{f(100 / d_r)} % više proizvodnje** sa istim ljudima i mašinama
""")
        st.caption('Brojevi se nigde ne čuvaju.')
        st.markdown("""
Niska polazna osnova je zato i najveća prilika: rezerva kapaciteta već postoji, u istim mašinama i ljudima.
KAIZA meri udeo operativnog vremena u svakom periodu, na dve osnove — samo za redovno vreme i zajedno sa
prekovremenim radom — i pokazuje gde se vreme gubi: po radnom mestu i po vrsti uzroka. Svaka preduzeta mera
proverava se u sledećem periodu.
""")

else:
    with tekst:
        st.header('Test u proizvodnji')
        st.markdown("""
Tražimo **5 pogona** za ekskluzivni pristup razvojnom programu KAIZA System i test u proizvodnji,
**do 45 dana**. Potrebni su
računar i telefon (ili tablet) poslovođe — bez dodatne opreme i bez povezivanja
sa postojećim sistemima. Zajedno proveravamo sistem u stvarnim uslovima Vašeg
pogona.

**Zainteresovani ste?** Javite se za kratak razgovor — objasniću Vam
metodologiju rada i kako izgleda uvođenje u Vaš pogon.
""")
        kontakt()

st.divider()
kol1, kol2, kol3 = st.columns([1, 3, 1])
with kol1:
    if st.session_state.korak > 0:
        if st.button('← Nazad', key='nazad'):
            st.session_state.korak -= 1
            st.rerun()
with kol3:
    if st.session_state.korak < len(KORACI) - 1:
        if st.button('Napred →', key='napred'):
            st.session_state.korak += 1
            st.rerun()
