# -*- coding: utf-8 -*-
# Kalkulator kosztu budowy domu (kolejka automatu, 2026-10-20).
from calc3 import _H

CALC5={}
CALC5['koszt-budowy']=dict(title='Koszt budowy domu: stan surowy, deweloperski, pod klucz',
 desc='Policz koszt budowy domu dla stanu surowego, deweloperskiego i pod klucz. Wpisz metraż i własne stawki z ofert, a kalkulator pokaże różnicę.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Koszt budowy domu: stan surowy, deweloperski czy pod klucz</h1>
<p class="lead">Podaj metraż i stawkę za metr z ofert wykonawców. Kalkulator pokaże koszt dla każdego standardu i różnicę między nimi. Stawki w polach są przykładowe, zamień je na własne.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="m2">Powierzchnia użytkowa (m²)</label><input id="m2" type="number" value="120" min="0" step="1"></div>
<div><label for="std">Standard, który liczysz</label><select id="std"><option value="0">stan surowy zamknięty</option><option value="1" selected>stan deweloperski</option><option value="2">pod klucz</option></select></div>
<div><label for="kor">Korekta regionalna (%)</label><input id="kor" type="number" value="0" step="1"></div>
<div><label for="zap">Zapas na nieprzewidziane (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<h3>Stawki netto za m² (przykładowe, wpisz z ofert)</h3>
<div class="grid">
<div><label for="s0">Stan surowy zamknięty (zł/m²)</label><input id="s0" type="number" value="1800" min="0" step="10"></div>
<div><label for="s1">Stan deweloperski (zł/m²)</label><input id="s1" type="number" value="3000" min="0" step="10"></div>
<div><label for="s2">Pod klucz (zł/m²)</label><input id="s2" type="number" value="4200" min="0" step="10"></div>
</div>
<p class="mut">Stawki i zapas to przykłady, nie dane rynkowe. Korekta regionalna to różnica między Twoim regionem a ofertami, 0 oznacza bez korekty. Bazę cen jednostkowych znajdziesz na <a href="/ceny-budowlane">stronie cen</a>.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Koszt netto to metraż razy stawka za metr wybranego standardu. Potem dolicza się korektę regionalną i zapas na nieprzewidziane. VAT nie jest wliczony. Jego stawka zależy od umowy i warunków, więc sprawdź ją na <a href="/vat-budowa">stronie o VAT 8% czy 23%</a>.</p>
<h2>Co zwykle jest w każdym standardzie</h2>
<table><thead><tr><th>Standard</th><th>Zwykle w cenie</th></tr></thead><tbody>
<tr><td>Stan surowy zamknięty</td><td>Fundamenty, ściany, strop, dach z pokryciem, okna i drzwi zewnętrzne.</td></tr>
<tr><td>Stan deweloperski</td><td>To samo co wyżej, plus tynki, wylewki i instalacje doprowadzone do punktów. Podłóg i łazienek zwykle nie ma.</td></tr>
<tr><td>Pod klucz</td><td>Wykończenie gotowe do mieszkania: podłogi, łazienki, kuchnia i malowanie.</td></tr>
</tbody></table>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Stan deweloperski to nie pod klucz.</b> Różnica często wychodzi dopiero przy odbiorze. Sprawdź w specyfikacji, czy tynki, wylewki i instalacje są w cenie.</div>
<div class="tip"><b>Najniższa stawka może nie mieć wszystkiego.</b> Oferta bez instalacji albo bez ogrzewania wygląda tanio tylko na papierze. Porównuj oferty z tym samym zakresem.</div>
<div class="tip"><b>Poza stawką za m² zostają przyłącza, projekt i zagospodarowanie działki.</b> Liczy się je osobno. Zobacz <a href="/przylacza">przyłącza do domu</a>.</div>
<h2>Finansowanie</h2>
<p>Jeśli budujesz na kredyt, porównaj oferty przed podpisaniem umowy. Sprawdzaj RRSO i całkowity koszt kredytu, a nie tylko wysokość raty.</p>
<a class="cta" href="#" rel="sponsored nofollow">Porównaj oferty kredytu hipotecznego</a>
<p class="mut">To link partnerski. Kalkulator raty znajdziesz na <a href="/kredyt">stronie kredytu</a>.</p>
<p>Powiązane: <a href="/konfigurator-domu">konfigurator domu z kosztem elementów</a>, <a href="/harmonogram">harmonogram budowy</a>, <a href="/ceny-budowlane">ceny materiałów i robocizny</a>.</p>
</main>''',
 script=_H+r'''const STD=["stan surowy zamknięty","stan deweloperski","pod klucz"];
function kosztCalc(m2,st,kor,zap){return m2*st*(1+kor/100)*(1+zap/100);}
function licz(){
  const m2=v("m2"), kor=v("kor"), zap=v("zap"), sel=+$("std").value;
  const r=[v("s0"),v("s1"),v("s2")];
  const tot=r.map(st=>kosztCalc(m2,st,kor,zap));
  const d1=tot[1]-tot[0], d2=tot[2]-tot[1];
  $("wynik").innerHTML=`Koszt netto, ${STD[sel]}: <b>${f(tot[sel],0)} zł</b><br>Dla tego samego metrażu:<br>${STD.map((n,i)=>`${n}: <b>${f(tot[i],0)} zł</b>`).join("<br>")}<br>Z surowego do deweloperskiego dopłacasz <b>${f(d1,0)} zł</b>, z deweloperskiego do pod klucz <b>${f(d2,0)} zł</b>.<div class="mut">Metraż ${f(m2,0)} m², zapas ${f(zap,0)} %, korekta regionalna ${f(kor,0)} %. Stawki są przykładowe. Wynik to szacunek, nie wycena. VAT nie jest wliczony.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['malowanie']=dict(title='Malowanie: ile farby na ściany i sufit',
 desc='Policz litry farby na ściany i sufit pokoju z odjęciem okien i drzwi. Wpisz wydajność z karty produktu, a kalkulator doliczy zapas i opakowania.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Malowanie: ile farby na ściany i sufit</h1>
<p class="lead">Podaj wymiary pokoju, powierzchnię okien i drzwi oraz wydajność farby z karty produktu. Kalkulator policzy litry i liczbę opakowań z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="wy">Wysokość ścian (m)</label><input id="wy" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="otw">Okna i drzwi (m²)</label><input id="otw" type="number" value="3" min="0" step="0.1"></div>
<div><label for="suf">Malujemy sufit</label><select id="suf"><option value="1" selected>tak</option><option value="0">nie</option></select></div>
<div><label for="war">Liczba warstw</label><select id="war"><option value="1">1</option><option value="2" selected>2</option><option value="3">3</option></select></div>
<div><label for="wyd">Wydajność farby (m² z 1 l na warstwę)</label><input id="wyd" type="number" value="10" min="0" step="0.5"></div>
<div><label for="poj">Pojemność opakowania (l)</label><select id="poj"><option value="2.5">2,5</option><option value="5" selected>5</option><option value="10">10</option></select></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Wydajność 10 m² z litra to przykład. Wpisz wartość z karty swojej farby, bo zależy ona od podłoża i producenta.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Ściany to obwód pokoju razy wysokość, minus okna i drzwi. Sufit to długość razy szerokość, jeśli go malujesz. Powierzchnię mnożymy przez liczbę warstw, dzielimy przez wydajność z karty i dodajemy zapas. Opakowania liczymy w górę, bo farby nie kupisz na sztuki.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Okna i drzwi odejmij, ale nie zapominaj o ościeżach.</b> Boki otworu i ościeżnice też się maluje. Przy dużych otworach dolicz trochę farby, zamiast odejmować je co do centymetra.</div>
<div class="tip"><b>Sufit to osobna pozycja.</b> Jeśli go nie malujesz, wybierz „nie”, bo inaczej farby kupisz za dużo.</div>
<div class="tip"><b>Wydajność z etykiety to wartość idealna.</b> Na chłonnym tynku i przy dwóch warstwach zużycie rośnie. Zostaw zapas.</div>
<div class="tip"><b>Odcienie z różnych partii bywają różne.</b> Kup całą ilość naraz, nawet z zapasem, żeby ściana nie miała dwóch kolorów.</div>
<p>Powiązane: <a href="/wylewka">wylewka</a>, <a href="/ocieplenie">ocieplenie ścian</a>, <a href="/kostka">kostka i płytki</a>.</p>
</main>''',
 script=_H+r'''function malCalc(dl,sz,wy,otw,suf,war,wyd,zap,poj){
  const sc=Math.max(0,2*(dl+sz)*wy-otw);
  const sf=suf?dl*sz:0;
  const m2=(sc+sf)*war;
  const litry=m2/wyd*(1+zap/100);
  const opak=Math.ceil(litry/poj-1e-9);
  return {sc,sf,m2,litry,opak};
}
function licz(){
  const wyd=v("wyd");
  if(!(wyd>0)){$("wynik").innerHTML="Wpisz wydajność farby z karty produktu, większą od zera.";return;}
  const r=malCalc(v("dl"),v("sz"),v("wy"),v("otw"),$("suf").value==="1",+$("war").value,wyd,v("zap"),+$("poj").value);
  $("wynik").innerHTML=`Pole do malowania: <b>${f(r.m2,1)} m²</b><br>Ściany: ${f(r.sc,1)} m², sufit: ${f(r.sf,1)} m²<br>Farby z zapasem: <b>${f(r.litry,1)} l</b><br>Opakowania po ${f(+$("poj").value,1)} l: <b>${r.opak} szt.</b><div class="mut">Wynik to szacunek. Wydajność sprawdź w karcie produktu, a przy zakupie weź zapas z tej samej partii.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['tynk']=dict(title='Tynk na ściany: ile worków kupić',
 desc='Policz, ile worków tynku na ściany pokoju, z odjęciem okien i drzwi. Grubość i zużycie wpisz z karty produktu, a kalkulator doda zapas.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Tynk na ściany: ile worków kupić</h1>
<p class="lead">Podaj wymiary pokoju, okna i drzwi, grubość warstwy oraz zużycie z karty produktu. Kalkulator policzy kilogramy tynku i liczbę worków z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="wy">Wysokość ścian (m)</label><input id="wy" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="otw">Okna i drzwi (m²)</label><input id="otw" type="number" value="3" min="0" step="0.1"></div>
<div><label for="gr">Grubość warstwy (mm)</label><input id="gr" type="number" value="10" min="0" step="1"></div>
<div><label for="zuz">Zużycie z karty (kg na m² na 1 mm)</label><input id="zuz" type="number" value="1.5" min="0" step="0.05"></div>
<div><label for="wrk">Pojemność worka (kg)</label><select id="wrk"><option value="20">20</option><option value="25" selected>25</option><option value="30">30</option></select></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Grubość 10 mm i zużycie 1,5 kg na m² na 1 mm to przykłady. Wpisz wartości z karty swojego tynku, bo zależą od rodzaju tynku i podłoża. Pole sufitu kalkulator nie liczy.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia ścian to obwód pokoju razy wysokość, minus okna i drzwi. Zużycie z karty podaje, ile kilogramów tynku idzie na 1 m² przy grubości 1 mm. Mnożymy to przez grubość warstwy i powierzchnię, dodajemy zapas, a worki liczymy w górę.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Grubość na ścianie to nie zawsze grubość z karty.</b> Nierówna ściana wymaga grubszej warstwy w miejscach ubytków. Przy większej grubości zużycie rośnie, więc zostaw zapas.</div>
<div class="tip"><b>Zużycie zależy od podłoża.</b> Na mocno chłonnym bloczku tynk wsiąka szybciej, a zużycie rośnie. Sprawdź warunki na karcie produktu.</div>
<div class="tip"><b>Otwarty albo zawilgocony worek traci jakość.</b> Kupuj tyle, ile zużyjesz w ciągu kilku dni, a resztę dokupuj w razie potrzeby.</div>
<div class="tip"><b>Sufit to osobna pozycja.</b> Ten kalkulator liczy same ściany. Sufit policz osobno, bo grubość i zużycie bywają inne.</div>
<p>Powiązane: <a href="/malowanie">malowanie: ile farby</a>, <a href="/wylewka">wylewka</a>, <a href="/ocieplenie">ocieplenie ścian</a>.</p>
</main>''',
 script=_H+r'''function tynkCalc(dl,sz,wy,otw,gr,zuz,wrk,zap){
  const sc=Math.max(0,2*(dl+sz)*wy-otw);
  const kg=sc*gr*zuz*(1+zap/100);
  const worki=Math.ceil(kg/wrk-1e-9);
  return {sc,kg,worki};
}
function licz(){
  const gr=v("gr"), zuz=v("zuz");
  if(!(gr>0)||!(zuz>0)){$("wynik").innerHTML="Wpisz grubość warstwy i zużycie z karty produktu, większe od zera.";return;}
  const r=tynkCalc(v("dl"),v("sz"),v("wy"),v("otw"),gr,zuz,+$("wrk").value,v("zap"));
  $("wynik").innerHTML=`Powierzchnia ścian: <b>${f(r.sc,1)} m²</b><br>Tynku z zapasem: <b>${f(r.kg,0)} kg</b><br>Worki po ${f(+$("wrk").value,0)} kg: <b>${r.worki} szt.</b><div class="mut">Wynik to szacunek. Zużycie i grubość sprawdź w karcie produktu. Sufit nie jest wliczony.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['sufit-gk']=dict(title='Sufit z płyt GK: ile płyt i profili',
 desc='Policz płyty GK i profile nośne na sufit podwieszany. Podaj wymiary pomieszczenia, rozstaw i długość profilu z karty systemu, a kalkulator doda zapas.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Sufit z płyt GK: ile płyt i profili kupić</h1>
<p class="lead">Podaj wymiary pomieszczenia, wielkość płyty i rozstaw profili z karty systemu. Kalkulator policzy płyty i metry profili z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pomieszczenia (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pomieszczenia (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="pl">Płyta GK, długość</label><select id="pl"><option value="2" selected>1200 × 2000 mm</option><option value="2.5">1200 × 2500 mm</option></select></div>
<div><label for="roz">Rozstaw profili nośnych (cm)</label><select id="roz"><option value="40">40</option><option value="50">50</option><option value="60" selected>60</option></select></div>
<div><label for="osi">Profile biegną wzdłuż</label><select id="osi"><option value="L" selected>długości pomieszczenia</option><option value="W">szerokości pomieszczenia</option></select></div>
<div><label for="dp">Długość profilu (m)</label><select id="dp"><option value="3">3,0</option><option value="3.6" selected>3,6</option><option value="4">4,0</option></select></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Zapas 10 % to założenie, zmień je wg uznania. Rozstaw i długość profilu podaj z karty systemu, bo zależą od obciążenia i producenta.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia to długość razy szerokość pomieszczenia. Płyty liczymy z powierzchni z zapasem, dzieląc ją przez powierzchnię jednej płyty: 1,2 m szerokości razy jej długość. Wynik zaokrąglamy w górę. Profile nośne: liczba rzędów to odległość między ścianami podzielona przez rozstaw, plus rząd przy ścianie. Każdy rząd ma długość wybranej osi pomieszczenia. Metry bieżące mnożymy przez zapas i dzielimy na profile po wybranej długości.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Rozstaw zależy od systemu, a nie od wygody montażu.</b> Płyta cięższa albo lampa w suficie wymaga gęstszego rozstawu. Wpisz wartość z karty systemu, zanim kupisz profile.</div>
<div class="tip"><b>Profile obwodowe i wieszaki to osobna pozycja.</b> Kalkulator liczy profile nośne i płyty. Wieszaki, wkręty i profile przy ścianach policz wg systemu producenta.</div>
<div class="tip"><b>W wilgotnych pomieszczeniach materiał jest inny.</b> W łazience i kuchni stosuje się płyty odporne na wilgoć. Wymiary te same, ale cena i zalecenia już inne.</div>
<p>Powiązane: <a href="/malowanie">malowanie: ile farby</a>, <a href="/tynk">tynk na ściany</a>, <a href="/sciana-dzialowa">ścianka z płyt GK</a>.</p>
</main>''',
 script=_H+r'''function gkCalc(L,W,plDl,roz,osi,zap,dp){
  const A=L*W;
  const plA=1.2*plDl;
  const plyty=Math.ceil(A*(1+zap/100)/plA-1e-9);
  const across=osi==="L"?W:L;
  const along=osi==="L"?L:W;
  const rzedy=Math.floor(across*100/roz+1e-9)+1;
  const mb=rzedy*along*(1+zap/100);
  const sztuk=Math.ceil(mb/dp-1e-9);
  return {A,plyty,rzedy,mb,sztuk};
}
function licz(){
  const r=gkCalc(v("dl"),v("sz"),+$("pl").value,+$("roz").value,$("osi").value,v("zap"),+$("dp").value);
  $("wynik").innerHTML=`Powierzchnia sufitu: <b>${f(r.A,1)} m²</b><br>Płyty GK z zapasem: <b>${r.plyty} szt.</b><br>Profile nośne: <b>${f(r.mb,1)} mb</b>, czyli <b>${r.sztuk} szt.</b> po ${f(+$("dp").value,1)} m<div class="mut">Rzędów profili: ${r.rzedy}. Wieszaki, wkręty i profile obwodowe liczy się osobno. Wynik to szacunek, nie projekt.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['panele-podlogowe']=dict(title='Panele podłogowe: ile paczek kupić',
 desc='Ile paczek paneli kupić na podłogę. Podaj wymiary pokoju, zapas na docinki i m² w paczce z karty produktu, a kalkulator policzy resztę.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Panele podłogowe: ile paczek kupić</h1>
<p class="lead">Podaj wymiary pokoju, zapas na docinki i ilość m² w paczce z karty produktu. Kalkulator policzy liczbę paczek i ile zostanie z nich na zapas.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="zap">Zapas na docinki (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
<div><label for="m2p">m² w paczce (z karty produktu)</label><input id="m2p" type="number" value="2" min="0" step="0.01"></div>
</div>
<p class="mut">Zapas 10 % to założenie, zmień je wg układu. Ilość m² w paczce podaj z karty swojego produktu, bo różni się między producentami. Wartość 2 m² to przykład.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia to długość razy szerokość pokoju. Dodajemy zapas na docinki przy ścianach i progach, a wynik dzielimy przez m² w paczce. Liczbę paczek zaokrąglamy w górę, bo panelu nie kupisz na sztuki.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Układ na skos i wąski pokój zjadają więcej docinków.</b> Przy 10 % zapasu proste układy się mieszczą, ale przy skosie warto dać więcej.</div>
<div class="tip"><b>Paczki z różnych partii mogą różnić się odcieniem.</b> Kupuj komplet z jednej partii, a zapas zostaw w tej samej.</div>
<div class="tip"><b>Panele nie wybaczą nierównego podłoża.</b> Na krzywej wylewce zaczną skrzypieć i odstawać. To kwestia podłoża, nie ilości paczek.</div>
<div class="tip"><b>Podkład i listwy to osobna pozycja.</b> Kalkulator liczy same panele. Podkład, listwy i profile dylatacyjne kupuj osobno.</div>
<p>Powiązane: <a href="/wylewka">wylewka pod podłogę</a>, <a href="/kostka">kostka i płytki</a>, <a href="/malowanie">malowanie ścian</a>.</p>
</main>''',
 script=_H+r'''function paneleCalc(dl,sz,zap,m2p){
  const A=dl*sz;
  const potrzeba=A*(1+zap/100);
  const paczki=Math.ceil(potrzeba/m2p-1e-9);
  const razem=paczki*m2p;
  return {A,potrzeba,paczki,razem,nadwyzka:razem-A};
}
function licz(){
  const m2p=v("m2p");
  if(!(m2p>0)){$("wynik").innerHTML="Wpisz ilość m² w paczce z karty produktu, większą od zera.";return;}
  const r=paneleCalc(v("dl"),v("sz"),v("zap"),m2p);
  $("wynik").innerHTML=`Powierzchnia pokoju: <b>${f(r.A,2)} m²</b><br>Z zapasem na docinki: <b>${f(r.potrzeba,2)} m²</b><br>Paczek do kupienia: <b>${r.paczki} szt.</b><br>Razem w paczkach: ${f(r.razem,2)} m², nadwyżka ${f(r.nadwyzka,2)} m²<div class="mut">Wynik to szacunek. Podkład i listwy liczy się osobno. Sprawdź m² w paczce w karcie produktu.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['welna-strop']=dict(title='Wełna na strop poddasza: ile opakowań kupić',
 desc='Ile opakowań wełny na strop poddasza. Podaj wymiary stropu, grubość z projektu i m² w opakowaniu z karty produktu, a kalkulator doliczy zapas.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Wełna na strop poddasza: ile opakowań kupić</h1>
<p class="lead">Podaj wymiary stropu, grubość warstwy z projektu oraz m² w opakowaniu z karty produktu. Kalkulator policzy opakowania z zapasem i objętość wełny.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość stropu (m)</label><input id="dl" type="number" value="6" min="0" step="0.1"></div>
<div><label for="sz">Szerokość stropu (m)</label><input id="sz" type="number" value="5" min="0" step="0.1"></div>
<div><label for="prz">Odejmij przeszkody (m²)</label><input id="prz" type="number" value="0" min="0" step="0.1"></div>
<div><label for="gr">Grubość warstwy z projektu (cm)</label><input id="gr" type="number" value="20" min="0" step="1"></div>
<div><label for="m2o">m² w opakowaniu (z karty produktu)</label><input id="m2o" type="number" value="3.6" min="0" step="0.01"></div>
<div><label for="zap">Zapas na docinki (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Grubość 20 cm i 3,6 m² w opakowaniu to przykłady. Grubość bierz z projektu, a m² z karty produktu. Zapas 10 % to założenie.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia stropu to długość razy szerokość, minus przeszkody, na przykład komin albo właz. Dodajemy zapas na docinki przy belkach i krawędziach. Opakowania liczymy w górę. Objętość wełny to powierzchnia z zapasem razy grubość warstwy, bo tyle materiału realnie się układa.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Grubość bierze się z projektu, nie z oferty sprzedawcy.</b> Wymagany współczynnik U wynika z przepisów. Sprawdź go na stronie o <a href="/wspolczynnik-u">współczynniku U</a>, zanim kupisz wełnę.</div>
<div class="tip"><b>Wełny nie ściskaj na siłę.</b> Wciśnięta między belki traci grubość i część izolacyjności. Lepiej dobrać wełnę na rozstaw belek niż ją wciskać.</div>
<div class="tip"><b>Od strony ciepłej potrzebna jest paroizolacja.</b> Bez niej para z domu skrapla się w wełnie, a ona przestaje izolować. Folię kupujesz osobno.</div>
<div class="tip"><b>Docinki przy belkach zjadają zapas.</b> Rozstaw belek rzadko jest idealnie równy. Zostaw zapas, a nie kupuj na styk.</div>
<p>Powiązane: <a href="/ocieplenie">ocieplenie ścian</a>, <a href="/dach">dach</a>, <a href="/wspolczynnik-u">współczynnik U ściany i dachu</a>.</p>
</main>''',
 script=_H+r'''function welnaCalc(dl,sz,prz,gr,m2o,zap){
  const A=Math.max(0,dl*sz-prz);
  const potrzeba=A*(1+zap/100);
  const opak=Math.ceil(potrzeba/m2o-1e-9);
  const razem=opak*m2o;
  const obj=potrzeba*gr/100;
  return {A,potrzeba,opak,razem,obj};
}
function licz(){
  const m2o=v("m2o");
  if(!(m2o>0)){$("wynik").innerHTML="Wpisz ilość m² w opakowaniu z karty produktu, większą od zera.";return;}
  const r=welnaCalc(v("dl"),v("sz"),v("prz"),v("gr"),m2o,v("zap"));
  $("wynik").innerHTML=`Powierzchnia stropu: <b>${f(r.A,2)} m²</b><br>Z zapasem na docinki: <b>${f(r.potrzeba,2)} m²</b><br>Opakowań do kupienia: <b>${r.opak} szt.</b><br>Razem w opakowaniach: ${f(r.razem,2)} m²<br>Objętość wełny z zapasem: <b>${f(r.obj,2)} m³</b><div class="mut">Wynik to szacunek. Grubość i współczynnik U sprawdź w projekcie. Paroizolacji nie wliczono.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['listwy-przypodlogowe']=dict(title='Listwy przypodłogowe: ile metrów kupić',
 desc='Ile metrów bieżących listew przypodłogowych kupić. Podaj wymiary pokoju, szerokość drzwi i długość listwy z karty produktu, a kalkulator doliczy zapas.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Listwy przypodłogowe: ile metrów kupić</h1>
<p class="lead">Podaj wymiary pokoju, liczbę drzwi i ich szerokość oraz długość listwy z karty produktu. Kalkulator policzy metry bieżące i liczbę sztuk z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="nd">Liczba drzwi w obwodzie</label><input id="nd" type="number" value="1" min="0" step="1"></div>
<div><label for="szd">Szerokość jednych drzwi (m)</label><input id="szd" type="number" value="0.9" min="0" step="0.05"></div>
<div><label for="ld">Długość listwy z karty (m)</label><select id="ld"><option value="2">2,0</option><option value="2.5" selected>2,5</option><option value="3">3,0</option></select></div>
<div><label for="zap">Zapas na cięcia i narożniki (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Szerokość drzwi 0,9 m to przykład, wpisz wymiar swoich drzwi. Zapas 10 % to założenie, zwiększ go przy wielu narożnikach.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Obwód pokoju to dwa razy suma długości i szerokości. Od obwodu odejmujemy szerokości drzwi, bo tam listwy nie ma. Do wyniku dodajemy zapas na cięcia pod kątem 45 stopni w narożnikach. Liczbę listew zaokrąglamy w górę, według długości z karty.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Odejmij przejścia i drzwi, ale nie okna.</b> Pod oknem ściana zwykle też stoi przy podłodze, więc listwa biegnie dalej.</div>
<div class="tip"><b>Narożniki zjadają materiał.</b> Każde cięcie pod kątem 45 stopni coś kosztuje. Przy wielu narożnikach zostaw większy zapas.</div>
<div class="tip"><b>Listwa z tej samej kolekcji co podłoga.</b> Kolor i wykończenie bywają różne między kolekcjami, więc zamawiaj razem z panelami.</div>
<p>Powiązane: <a href="/panele-podlogowe">panele podłogowe: ile paczek</a>, <a href="/malowanie">malowanie ścian</a>, <a href="/wylewka">wylewka pod podłogę</a>.</p>
</main>''',
 script=_H+r'''function listwyCalc(dl,sz,nd,szd,ld,zap){
  const obw=2*(dl+sz);
  const mb=Math.max(0,obw-nd*szd);
  const zm=mb*(1+zap/100);
  const sztuk=Math.ceil(zm/ld-1e-9);
  return {obw,mb,zm,sztuk,razem:sztuk*ld};
}
function licz(){
  const ld=+$("ld").value;
  const r=listwyCalc(v("dl"),v("sz"),v("nd"),v("szd"),ld,v("zap"));
  $("wynik").innerHTML=`Obwód pokoju: <b>${f(r.obw,2)} m</b><br>Listwa bez drzwi: <b>${f(r.mb,2)} mb</b><br>Z zapasem: <b>${f(r.zm,2)} mb</b><br>Listew do kupienia: <b>${r.sztuk} szt.</b> po ${f(ld,1)} m, razem ${f(r.razem,1)} m<div class="mut">Wynik to szacunek. Długość listwy i zapas sprawdź w karcie produktu i na swoim rzucie.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['rynny']=dict(title='Rynny i rury spustowe: ile metrów kupić',
 desc='Ile rynny i rur spustowych kupić. Podaj długość okapu, rozstaw rur i wysokość pionów, a kalkulator policzy odcinki z zapasem na łączniki.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Rynny i rury spustowe: ile metrów kupić</h1>
<p class="lead">Podaj długość okapu, rozstaw rur spustowych i wysokość pionów. Kalkulator policzy odcinki rynny i rur z zapasem na łączniki.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="ok">Długość okapu, czyli rynny (m)</label><input id="ok" type="number" value="12" min="0" step="0.1"></div>
<div><label for="roz">Rozstaw rur spustowych (m)</label><input id="roz" type="number" value="10" min="0.5" step="0.5"></div>
<div><label for="h">Wysokość pionu od rynny do gruntu (m)</label><input id="h" type="number" value="6" min="0" step="0.1"></div>
<div><label for="dlr">Długość odcinka rynny z karty (m)</label><select id="dlr"><option value="3">3,0</option><option value="4" selected>4,0</option></select></div>
<div><label for="dlp">Długość odcinka rury z karty (m)</label><select id="dlp"><option value="2">2,0</option><option value="3" selected>3,0</option></select></div>
<div><label for="zap">Zapas na łączniki i narożniki (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Okap 12 m, rozstaw rur 10 m i wysokość 6 m to przykłady. Wpisz wymiary ze swojego rzutu i z projektu. Zapas 10 % to założenie.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Liczba pionów to okap podzielony przez rozstaw rur, zaokrąglony w górę, ale nie mniej niż jeden. Rynnę liczymy z zapasem na łączniki i narożniki, a potem dzielimy na odcinki z karty. Każdy pion to wysokość podzielona przez długość odcinka rury, w górę. Pionów mnożymy przez liczbę odcinków.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Rynna musi mieć spadek w stronę rury.</b> Bez spadku woda stoi w rynnie, zalega w łączeniach i z czasem przecieka.</div>
<div class="tip"><b>Piony trzeba postawić też w narożnikach.</b> Dodaj je tam, gdzie woda spływa z dwóch połaci, nawet jeśli wypadają blisko siebie.</div>
<div class="tip"><b>Woda z dachu musi odpłynąć od fundamentów.</b> Rury kończą się nad opaską albo odprowadzeniem. Zobacz <a href="/hydroizolacja-fundamentow">hydroizolację fundamentów</a>.</div>
<div class="tip"><b>Systemy PVC i metalowe mają inne odcinki i łączniki.</b> Sprawdź kartę wybranego systemu, zanim policzysz.</div>
<p>Powiązane: <a href="/dach">dach</a>, <a href="/ocieplenie">ocieplenie ścian</a>.</p>
</main>''',
 script=_H+r'''function rynnyCalc(ok,roz,h,dlr,dlp,zap){
  const n=ok>0?Math.max(1,Math.ceil(ok/roz-1e-9)):0;
  const rynnaMb=ok*(1+zap/100);
  const rynnaSzt=ok>0?Math.ceil(rynnaMb/dlr-1e-9):0;
  const pionSzt=h>0?Math.ceil(h/dlp-1e-9):0;
  const rurySzt=n*pionSzt;
  return {n,rynnaMb,rynnaSzt,pionSzt,rurySzt,ruryMb:n*h};
}
function licz(){
  const roz=v("roz");
  if(!(roz>0)){$("wynik").innerHTML="Wpisz rozstaw rur spustowych większy od zera.";return;}
  const dlr=+$("dlr").value, dlp=+$("dlp").value;
  const r=rynnyCalc(v("ok"),roz,v("h"),dlr,dlp,v("zap"));
  $("wynik").innerHTML=`Rynna z zapasem: <b>${f(r.rynnaMb,2)} mb</b>, czyli <b>${r.rynnaSzt} szt.</b> po ${f(dlr,1)} m<br>Piony rur spustowych: <b>${r.n} szt.</b><br>Rury: <b>${r.rurySzt} szt.</b> (na pion: ${r.pionSzt}, odcinki po ${f(dlp,1)} m), łącznie ${f(r.ruryMb,1)} mb<div class="mut">Wynik to szacunek. Rozstaw rur i spadek sprawdź w projekcie. Narożniki, uchwyty i denka liczy się osobno.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['plytki']=dict(title='Płytki w łazience: ile m², kleju i fugi',
 desc='Ile płytek, worków kleju i fugi kupić do łazienki lub kuchni. Podaj wymiary pokoju, otwory i wymiar płytki, a kalkulator doliczy zapas.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Płytki w łazience: ile m², kleju i fugi</h1>
<p class="lead">Podaj wymiary pomieszczenia, otwory i wymiar płytki. Kalkulator policzy metry płytek z zapasem, worki kleju i fugi.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pomieszczenia (m)</label><input id="dl" type="number" value="2.5" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pomieszczenia (m)</label><input id="sz" type="number" value="2" min="0" step="0.1"></div>
<div><label for="tryb">Co płytkujemy</label><select id="tryb"><option value="pw" selected>Podłogę i ściany</option><option value="p">Tylko podłogę</option><option value="s">Tylko ściany</option></select></div>
<div><label for="wy">Wysokość płytek na ścianie (m)</label><input id="wy" type="number" value="2.4" min="0" step="0.1"></div>
<div><label for="otw">Drzwi, okna, wnęki (m²)</label><input id="otw" type="number" value="1.6" min="0" step="0.1"></div>
<div><label for="dlp">Długość płytki (cm)</label><input id="dlp" type="number" value="60" min="1" step="1"></div>
<div><label for="szp">Szerokość płytki (cm)</label><input id="szp" type="number" value="30" min="1" step="1"></div>
<div><label for="zap">Zapas na docinki (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
<div><label for="opak">Metry kwadratowe w opakowaniu (z karty)</label><input id="opak" type="number" value="1.44" min="0" step="0.01"></div>
<div><label for="klej">Zużycie kleju (kg na m²)</label><input id="klej" type="number" value="5" min="0" step="0.5"></div>
<div><label for="wklej">Worek kleju (kg)</label><select id="wklej"><option value="20">20</option><option value="25" selected>25</option></select></div>
<div><label for="gr">Grubość płytki (mm)</label><input id="gr" type="number" value="8" min="0" step="1"></div>
<div><label for="spo">Szerokość spoiny (mm)</label><input id="spo" type="number" value="2" min="0" step="0.5"></div>
<div><label for="gf">Gęstość fugi (kg na dm³)</label><input id="gf" type="number" value="1.6" min="0" step="0.1"></div>
<div><label for="wfuga">Worek fugi (kg)</label><select id="wfuga"><option value="2">2</option><option value="5" selected>5</option><option value="10">10</option></select></div>
</div>
<p class="mut">Pokój 2,5 × 2 m, płytki 60 × 30 cm, drzwi 0,8 × 2,0 m i zużycie kleju to przykłady. Wpisz dane ze swojego projektu i z kart produktów. Zapas dotyczy płytek, na układ na skos zwiększ go.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Podłoga to długość razy szerokość pokoju. Ściany to obwód razy wysokość płytek, minus otwory. Do płytek dolicz zapas i zaokrąglij liczbę opakowań w górę. Klej liczymy od powierzchni bez zapasu, bo zapas dotyczy tylko płytek. Fugę liczymy ze standardowego wzoru: (długość + szerokość płytki) podzielone przez ich iloczyn, razy grubość płytki, szerokość spoiny i gęstość fugi.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Płytki kupuj od razu w całości, z jednej partii.</b> Kolejna partia może mieć lekko inny odcień, a dokupienie tej samej bywa niemożliwe.</div>
<div class="tip"><b>Wysokość płytek nie zawsze równa się wysokości ściany.</b> Często płytkuje się do określonej wysokości, a wyżej zostaje farba. Wpisz wysokość, na której faktycznie kładziesz płytki.</div>
<div class="tip"><b>Narożniki i połączenie ze ścianą wypełnia się silikonem.</b> Fuga cementowa w narożniku pęka, bo ściana i podłoga pracują inaczej.</div>
<div class="tip"><b>Zużycie kleju zależy od zębatki i formatu płytki.</b> Duże płytki wymagają większej zębatki, a więc więcej kleju na metr. Sprawdź zalecenia na opakowaniu kleju.</div>
<p>Powiązane: <a href="/wylewka">wylewka</a>, <a href="/tynk">tynk na ściany</a>, <a href="/kostka">kostka i płytki na zewnątrz</a>.</p>
</main>''',
 script=_H+r'''function plytkiCalc(p){
  const podl=p.dl*p.sz;
  const sc=Math.max(0,2*(p.dl+p.sz)*p.wy-p.otw);
  const base=(p.tryb!=="s"?podl:0)+(p.tryb!=="p"?sc:0);
  const m2=base*(1+p.zap/100);
  const opak=Math.ceil(m2/p.opak-1e-9);
  const klejKg=base*p.klej;
  const workiKleju=p.wklej>0?Math.ceil(klejKg/p.wklej-1e-9):0;
  const fugaM2=(p.L+p.W)/(p.L*p.W)*p.gr*p.spo*p.gf;
  const fugaKg=base*fugaM2;
  const workiFugi=p.wfuga>0?Math.ceil(fugaKg/p.wfuga-1e-9):0;
  return {podl,sc,base,m2,opak,klejKg,workiKleju,fugaM2,fugaKg,workiFugi};
}
function licz(){
  const L=v("dlp")*10, W=v("szp")*10, opak=v("opak");
  if(!(opak>0)||!(L>0)||!(W>0)){$("wynik").innerHTML="Wpisz wymiary płytki i metry kwadratowe w opakowaniu, większe od zera.";return;}
  const wklej=+$("wklej").value, wfuga=+$("wfuga").value;
  const r=plytkiCalc({dl:v("dl"),sz:v("sz"),wy:v("wy"),otw:v("otw"),tryb:$("tryb").value,L,W,zap:v("zap"),opak,klej:v("klej"),wklej,gr:v("gr"),spo:v("spo"),gf:v("gf"),wfuga});
  $("wynik").innerHTML=`Powierzchnia do płytkowania: <b>${f(r.base,2)} m²</b><br>Płytki z zapasem: <b>${f(r.m2,2)} m²</b>, opakowań: <b>${r.opak}</b> (po ${f(opak,2)} m²)<br>Klej: <b>${f(r.klejKg,0)} kg</b>, worków: <b>${r.workiKleju}</b> (po ${f(wklej,0)} kg)<br>Fuga: <b>${f(r.fugaKg,1)} kg</b> (ok. ${f(r.fugaM2,3)} kg na m²), worków: <b>${r.workiFugi}</b> (po ${f(wfuga,0)} kg)<div class="mut">Wynik to szacunek. Zużycie kleju i gęstość fugi sprawdź w kartach produktów. Płytki liczone są z zapasem, klej i fugę liczymy od powierzchni bez zapasu.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['gladz']=dict(title='Gładź gipsowa: ile worków na ściany i sufit',
 desc='Ile worków gładzi gipsowej kupić na ściany i sufit. Podaj wymiary pokoju, otwory, grubość warstwy i zużycie z karty, a kalkulator doda zapas.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Gładź gipsowa: ile worków na ściany i sufit</h1>
<p class="lead">Podaj wymiary pokoju, okna i drzwi oraz grubość warstwy. Kalkulator policzy kilogramy gładzi i liczbę worków z zapasem, na same ściany albo razem z sufitem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="wy">Wysokość ścian (m)</label><input id="wy" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="otw">Okna i drzwi (m²)</label><input id="otw" type="number" value="3" min="0" step="0.1"></div>
<div><label for="suf">Dolicz sufit?</label><select id="suf"><option value="tak" selected>Tak, ściany i sufit</option><option value="nie">Nie, same ściany</option></select></div>
<div><label for="gr">Grubość warstwy (mm)</label><input id="gr" type="number" value="3" min="0" step="0.5"></div>
<div><label for="zuz">Zużycie z karty (kg na m² na 1 mm)</label><input id="zuz" type="number" value="1" min="0" step="0.05"></div>
<div><label for="wrk">Pojemność worka (kg)</label><select id="wrk"><option value="20" selected>20</option><option value="25">25</option></select></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Grubość 3 mm i zużycie 1 kg na m² na 1 mm to przykłady. Wpisz wartości z karty swojej gładzi, bo zależą od produktu i podłoża.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia to obwód pokoju razy wysokość ścian, minus okna i drzwi. Jeśli wybierzesz sufit, dodajemy do niego długość razy szerokość pokoju. Zużycie z karty podaje, ile kilogramów gładzi idzie na 1 m² przy grubości 1 mm. Mnożymy to przez grubość warstwy i powierzchnię, dodajemy zapas, a worki liczymy w górę.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Grubsza warstwa nie oznacza szybszego wykończenia.</b> Gładź nałożona za grubo pęka i długo schnie. Lepiej nałożyć dwie cienkie warstwy niż jedną grubą.</div>
<div class="tip"><b>Podłoże zagruntuj przed gładzią.</b> Chłonne podłoże wciąga wodę z gładzi i osłabia jej przyczepność. Grunt dobierz zgodnie z kartą produktu.</div>
<div class="tip"><b>Ościeża to dodatkowa powierzchnia.</b> Boki otworów trzeba też wygładzić. Kalkulator ich nie liczy, więc dolicz je ręcznie albo zwiększ zapas.</div>
<div class="tip"><b>Malujesz dopiero po wyschnięciu.</b> Mokra gładź pod farbą zmienia kolor i może pylić. Czas schnięcia podaje karta produktu i zależy od grubości oraz wilgotności pomieszczenia.</div>
<p>Powiązane: <a href="/tynk">tynk na ściany</a>, <a href="/malowanie">malowanie: ile farby</a>, <a href="/sufit-gk">sufit z płyt GK</a>.</p>
</main>''',
 script=_H+r'''function gladzCalc(dl,sz,wy,otw,suf,gr,zuz,wrk,zap){
  const sc=Math.max(0,2*(dl+sz)*wy-otw);
  const sufit=suf?dl*sz:0;
  const A=sc+sufit;
  const kg=A*gr*zuz*(1+zap/100);
  const worki=Math.ceil(kg/wrk-1e-9);
  return {sc,sufit,A,kg,worki};
}
function licz(){
  const gr=v("gr"), zuz=v("zuz");
  if(!(gr>0)||!(zuz>0)){$("wynik").innerHTML="Wpisz grubość warstwy i zużycie z karty produktu, większe od zera.";return;}
  const wrk=+$("wrk").value, suf=$("suf").value==="tak";
  const r=gladzCalc(v("dl"),v("sz"),v("wy"),v("otw"),suf,gr,zuz,wrk,v("zap"));
  $("wynik").innerHTML=`Powierzchnia ścian: <b>${f(r.sc,1)} m²</b>${suf?`<br>Sufit: <b>${f(r.sufit,1)} m²</b>`:""}<br>Gładzi z zapasem: <b>${f(r.kg,0)} kg</b><br>Worki po ${f(wrk,0)} kg: <b>${r.worki} szt.</b><div class="mut">Wynik to szacunek. Zużycie i grubość sprawdź w karcie produktu. Ościeży i wnęk kalkulator nie liczy.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['parapety']=dict(title='Parapety: ile metrów kupić',
 desc='Ile parapetów wewnętrznych i zewnętrznych kupić do okien. Podaj liczbę i szerokość okien oraz długości odcinków z karty produktu, a kalkulator policzy zapas i odcinki.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Parapety: ile metrów kupić</h1>
<p class="lead">Podaj liczbę okien i ich szerokość. Kalkulator policzy parapety wewnętrzne i zewnętrzne, a potem odcinki z kart produktów, z zapasem na przycięcia.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="n">Liczba okien (szt.)</label><input id="n" type="number" value="6" min="0" step="1"></div>
<div><label for="szer">Szerokość okna z ramą (cm)</label><input id="szer" type="number" value="120" min="0" step="1"></div>
<div><label for="zak">Zakład w ścianę z każdej strony (cm)</label><input id="zak" type="number" value="5" min="0" step="1"></div>
<div><label for="zap">Zapas na przycięcia (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
<div><label for="dlw">Długość odcinka parapetu wewnętrznego z karty (cm)</label><input id="dlw" type="number" value="200" min="1" step="1"></div>
<div><label for="dlz">Długość odcinka parapetu zewnętrznego z karty (cm)</label><input id="dlz" type="number" value="200" min="1" step="1"></div>
</div>
<p class="mut">Szerokość 120 cm, zakład 5 cm, zapas 10 % i odcinki 200 cm to przykłady. Wpisz wymiary swoich okien i długości z kart produktów.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Długość jednego parapetu to szerokość okna plus zakład z każdej strony. Do liczby okien dolicz zapas na przycięcia. Potem sprawdzamy, ile całych parapetów zmieści się w jednym odcinku z karty. Jeśli parapet jest dłuższy niż odcinek, na jeden parapet bierzemy kilka odcinków.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Mierz okno z ramą, nie otwór w murze.</b> Parapet leży pod ramą. Otwór w ścianie jest szerszy o szczelinę montażową, więc to zły wymiar.</div>
<div class="tip"><b>Zakład liczy się z obu stron.</b> Parapet wchodzi w ścianę z lewej i z prawej. Gdy policzysz tylko szerokość okna, element wyjdzie za krótki.</div>
<div class="tip"><b>Zewnętrzny parapet ma spadek od budynku.</b> Woda ma spływać od ściany, a nie po niej. Bez spadku i wysunięcia nad elewację woda zalega i brudzi mur.</div>
<p>Powiązane: <a href="/gladz">gładź gipsowa</a>, <a href="/ocieplenie">ocieplenie ścian</a>, <a href="/rynny">rynny i rury spustowe</a>.</p>
</main>''',
 script=_H+r'''function parapetCalc(n,szer,zak,zap,dl){
  const len=szer+2*zak;
  const sztuk=Math.max(0,Math.ceil(n*(1+zap/100)-1e-9));
  const naOdc=Math.floor(dl/len+1e-9);
  const odcinki=Math.max(0,naOdc>=1?Math.ceil(sztuk/naOdc-1e-9):sztuk*Math.ceil(len/dl-1e-9));
  return {len,sztuk,naOdc,odcinki,mb:odcinki*dl/100};
}
function licz(){
  const szer=v("szer"), dlw=v("dlw"), dlz=v("dlz");
  if(!(szer>0)||!(dlw>0)||!(dlz>0)){$("wynik").innerHTML="Wpisz szerokość okna i długości odcinków z kart produktów, większe od zera.";return;}
  const n=v("n"), zak=v("zak"), zap=v("zap");
  const w=parapetCalc(n,szer,zak,zap,dlw);
  const z=parapetCalc(n,szer,zak,zap,dlz);
  $("wynik").innerHTML=`Parapet na jedno okno: <b>${f(w.len,0)} cm</b>, sztuk z zapasem: <b>${w.sztuk}</b><br>Wewnętrzne: odcinków z karty <b>${w.odcinki}</b> (łącznie ${f(w.mb,1)} mb)<br>Zewnętrzne: odcinków z karty <b>${z.odcinki}</b> (łącznie ${f(z.mb,1)} mb)<div class="mut">Wynik to szacunek. Długość odcinków i ich cenę sprawdź u sprzedawcy. Kalkulator tnie tylko całe parapety z jednego odcinka.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['folia']=dict(title='Folia paroizolacyjna: ile rolek kupić',
 desc='Ile rolek folii paroizolacyjnej lub membrany kupić na połać lub ścianę. Podaj wymiary powierzchni i rolki z karty, a kalkulator policzy pasy, zakłady i rolki.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Folia paroizolacyjna: ile rolek kupić</h1>
<p class="lead">Podaj wymiary połaci albo ściany oraz szerokość i długość rolki z karty. Kalkulator policzy pasy folii, zakłady i liczbę rolek.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="n">Liczba takich powierzchni (szt.)</label><input id="n" type="number" value="2" min="0" step="1"></div>
<div><label for="L">Długość powierzchni wzdłuż okapu lub ściany (m)</label><input id="L" type="number" value="10" min="0" step="0.1"></div>
<div><label for="H">Długość po skosie od okapu do kalenicy lub wysokość (m)</label><input id="H" type="number" value="4.5" min="0" step="0.1"></div>
<div><label for="Wr">Szerokość rolki z karty (m)</label><input id="Wr" type="number" value="1.5" min="0.1" step="0.05"></div>
<div><label for="Dr">Długość rolki z karty (m)</label><input id="Dr" type="number" value="50" min="0.1" step="1"></div>
<div><label for="zak">Zakład między pasami (cm)</label><input id="zak" type="number" value="10" min="0" step="1"></div>
<div><label for="nad">Naddatek na każdym końcu pasa (cm)</label><input id="nad" type="number" value="10" min="0" step="1"></div>
<div><label for="zap">Zapas na pasy (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Dwie połacie po 10 m i 4,5 m, rolka 1,5 × 50 m, zakład 10 cm, naddatek 10 cm i zapas 10 % to przykłady. Wpisz wymiary z projektu i dane rolki z karty produktu.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Pasy układamy poziomo, wzdłuż okapu, jeden nad drugim. Każdy pas dostaje naddatki na obu końcach. Szerokość pasa zmniejsza się o zakład, bo pasy zachodzą na siebie. Pasy liczymy z zapasem, a potem sprawdzamy, ile pasów zmieści się w jednej rolce. Jeśli pas jest dłuższy niż rolka, bierzemy na niego kilka rolek.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Paroizolacja idzie od strony ciepłej, membrana od zewnątrz.</b> Folia paroszczelna chroni wełnę przed parą z wnętrza. Membrana paroprzepuszczalna działa odwrotnie, więc nie wolno ich zamienić.</div>
<div class="tip"><b>Łączenia klei się taśmą do folii.</b> Sam zakład to za mało. Zwykła taśma nie trzyma na folii, więc użyj taśmy zalecanej przez producenta.</div>
<div class="tip"><b>Krótki pas i długa rolka to odpad.</b> Na małym dachu duża rolka zostawia dużo końcówek. Jeśli sprzedawca ma krótszą rolkę, weź ją.</div>
<div class="tip"><b>Folia ma przylegać, a nie zwisać.</b> Luźna płachta zbiera wilgoć i może dotykać izolacji. Mocuj ją zgodnie z instrukcją producenta.</div>
<p>Powiązane: <a href="/welna-strop">wełna na strop poddasza</a>, <a href="/dach">dach</a>, <a href="/ocieplenie">ocieplenie ścian</a>.</p>
</main>''',
 script=_H+r'''function folCalc(n,L,H,Wr,Dr,zak,nad,zap){
  const weff=Wr-zak/100;
  const Lp=L+2*nad/100;
  const pOne=Math.max(0,Math.ceil(H/weff-1e-9));
  const P=Math.max(0,Math.ceil(n*pOne*(1+zap/100)-1e-9));
  const naRolke=Lp<=Dr?Math.floor(Dr/Lp+1e-9):0;
  const R=P===0?0:(naRolke>=1?Math.ceil(P/naRolke-1e-9):P*Math.ceil(Lp/Dr-1e-9));
  return {weff,Lp,P,R,kupione:R*Dr*Wr,potrzebne:n*L*H};
}
function licz(){
  const L=v("L"), H=v("H"), Wr=v("Wr"), Dr=v("Dr"), zak=v("zak");
  if(!(L>0)||!(H>0)||!(Wr>0)||!(Dr>0)||!(Wr*100>zak)){$("wynik").innerHTML="Wpisz wymiary powierzchni i rolki większe od zera. Zakład musi być mniejszy od szerokości rolki.";return;}
  const r=folCalc(v("n"),L,H,Wr,Dr,zak,v("nad"),v("zap"));
  $("wynik").innerHTML=`Pas folii: <b>${f(r.Lp,2)} m</b> długości, pasów łącznie z zapasem: <b>${r.P}</b><br>Rolek: <b>${r.R} szt.</b> (po ${f(Dr,0)} m × ${f(Wr,2)} m)<br>Pole kupionych rolek: <b>${f(r.kupione,1)} m²</b>, pole powierzchni bez zakładów: <b>${f(r.potrzebne,1)} m²</b><div class="mut">Wynik to szacunek. Szerokość, długość rolki i sposób łączenia sprawdź w karcie produktu. Różnica między polami to odpad z końcówek i zakłady.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['tapety']=dict(title='Tapety: ile rolek kupić',
 desc='Ile rolek tapety kupić na pokój z odjęciem okien i drzwi. Podaj wymiary pokoju i rolki z karty, skok wzoru i naddatek, a kalkulator policzy pasy i rolki z zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Tapety: ile rolek kupić</h1>
<p class="lead">Podaj wymiary pokoju, okna i drzwi oraz dane rolki z karty. Kalkulator policzy pasy tapety, uwzględni dopasowanie wzoru i poda liczbę rolek z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="wy">Wysokość ścian (m)</label><input id="wy" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="otw">Okna i drzwi (m²)</label><input id="otw" type="number" value="3" min="0" step="0.1"></div>
<div><label for="szer">Szerokość rolki z karty (m)</label><input id="szer" type="number" value="0.53" min="0.1" step="0.01"></div>
<div><label for="Dr">Długość rolki z karty (m)</label><input id="Dr" type="number" value="10" min="0.1" step="0.5"></div>
<div><label for="skok">Skok wzoru z karty (cm, 0 to wzór jednolity)</label><input id="skok" type="number" value="0" min="0" step="1"></div>
<div><label for="nad">Naddatek na docięcie pasa (cm)</label><input id="nad" type="number" value="5" min="0" step="1"></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Pokój 4 × 3 m, wysokość 2,6 m, rolka 0,53 × 10 m i naddatek 5 cm to przykłady. Wpisz dane z kart produktów. Przy wzorze ustaw skok z karty, bo pasy się wtedy wydłużają.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia ścian to obwód pokoju razy wysokość, minus okna i drzwi. Dzielimy ją przez szerokość jednego pasa, żeby dostać liczbę pasów. Dodajemy zapas. Długość pasa to wysokość ściany z naddatkiem, a przy wzorze zaokrąglona w górę do pełnego skoku. Potem sprawdzamy, ile pasów zmieści się w jednej rolce.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Przy wzorze pas zaczyna się od tego samego miejsca.</b> Każdy pas musi mieć wzór w tym samym punkcie, więc część folii idzie na dopasowanie. Zwiększ zapas.</div>
<div class="tip"><b>Odcinki nad oknem i pod nim często się wykorzystuje.</b> Dlatego odjęcie okien daje wynik orientacyjny. Zapas zostaw na błędy przy cięciu.</div>
<div class="tip"><b>Rolka ma szerokość i długość, nie tylko metry.</b> Pasy nie mieszczą się w rolce idealnie, więc końcówki to odpad. Policz pasy, a nie metry kwadratowe.</div>
<div class="tip"><b>Podłoże musi być równe i zagruntowane.</b> Nierówna ściana prześwieca przez cienką tapetę. Grunt dobierz zgodnie z kartą tapety.</div>
<p>Powiązane: <a href="/gladz">gładź gipsowa</a>, <a href="/malowanie">malowanie: ile farby</a>, <a href="/tynk">tynk na ściany</a>.</p>
</main>''',
 script=_H+r'''function tapCalc(dl,sz,wy,otw,szer,Dr,nad,skok,zap){
  const A=Math.max(0,2*(dl+sz)*wy-otw);
  const pasy0=A>0?Math.ceil(A/(szer*wy)-1e-9):0;
  const pasy=Math.max(0,Math.ceil(pasy0*(1+zap/100)-1e-9));
  let dlPasa=wy*100+nad;
  if(skok>0) dlPasa=Math.ceil(dlPasa/skok-1e-9)*skok;
  const naRolke=Math.floor(Dr*100/dlPasa+1e-9);
  const rolki=pasy===0?0:(naRolke>=1?Math.ceil(pasy/naRolke-1e-9):pasy*Math.ceil(dlPasa/(Dr*100)-1e-9));
  return {A,pasy0,pasy,dlPasa,naRolke,rolki,kupione:rolki*Dr*szer};
}
function licz(){
  const szer=v("szer"), Dr=v("Dr");
  if(!(szer>0)||!(Dr>0)||!(v("wy")>0)){$("wynik").innerHTML="Wpisz wysokość ścian oraz wymiary rolki z karty, większe od zera.";return;}
  const r=tapCalc(v("dl"),v("sz"),v("wy"),v("otw"),szer,Dr,v("nad"),v("skok"),v("zap"));
  $("wynik").innerHTML=`Pasy tapety: <b>${r.pasy}</b>, każdy po <b>${f(r.dlPasa,0)} cm</b><br>Rolek: <b>${r.rolki} szt.</b> (po ${f(Dr,1)} m × ${f(szer,2)} m)<br>Pole rolek: <b>${f(r.kupione,1)} m²</b>, pole ścian netto: <b>${f(r.A,1)} m²</b><div class="mut">Wynik to szacunek. Szerokość, długość rolki i skok wzoru sprawdź w karcie produktu. Różnica między polami to odpad i odcinki nad oknami.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['pianka']=dict(title='Pianka montażowa: ile puszek na okna i drzwi',
 desc='Ile puszek pianki montażowej kupić na okna i drzwi. Podaj wymiary otworów i wydajność puszki z karty, a kalkulator policzy długość szczeliny z zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Pianka montażowa: ile puszek na okna i drzwi</h1>
<p class="lead">Podaj liczbę okien i drzwi oraz ich wymiary. Kalkulator policzy długość szczeliny do wypełnienia i liczbę puszek z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="n">Liczba okien (szt.)</label><input id="n" type="number" value="6" min="0" step="1"></div>
<div><label for="w">Szerokość okna z ramą (cm)</label><input id="w" type="number" value="120" min="0" step="1"></div>
<div><label for="h">Wysokość okna z ramą (cm)</label><input id="h" type="number" value="150" min="0" step="1"></div>
<div><label for="nd">Liczba drzwi (szt.)</label><input id="nd" type="number" value="1" min="0" step="1"></div>
<div><label for="wd">Szerokość drzwi z ościeżnicą (cm)</label><input id="wd" type="number" value="90" min="0" step="1"></div>
<div><label for="hd">Wysokość drzwi z ościeżnicą (cm)</label><input id="hd" type="number" value="210" min="0" step="1"></div>
<div><label for="wyd">Wydajność puszki z karty (mb szczeliny)</label><input id="wyd" type="number" value="10" min="0.1" step="0.5"></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Okna 120 × 150 cm, drzwi 90 × 210 cm, wydajność 10 mb i zapas 10 % to przykłady. Wydajność podaj z karty swojej pianki, bo zależy od szerokości szczeliny.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Okno uszczelniamy dookoła, więc szczelina to dwa razy szerokość plus dwa razy wysokość. Drzwi mają próg przy podłodze, którego się nie pianuje, więc liczymy dwie wysokości i szerokość. Długość szczeliny mnożymy przez zapas, a puszki liczymy w górę według wydajności z karty.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Pianka nie uszczelni sama.</b> Od wewnątrz i od zewnątrz szczelinę zabezpiecza się taśmami, każdą o innej roli. Sama pianka zostawia drogę dla pary i wody.</div>
<div class="tip"><b>Pianki nie wpycha się na pełno.</b> Rośnie po nałożeniu i przy przepełnieniu wygina ramę. Wtedy okno się zacina albo nie domyka.</div>
<div class="tip"><b>Pianka na zewnątrz wymaga osłony.</b> Promieniowanie UV ją niszczy, więc musi być przykryta tynkiem, obróbką albo taśmą zgodnie z kartą produktu.</div>
<p>Powiązane: <a href="/folia">folia paroizolacyjna</a>, <a href="/tynk">tynk na ściany</a>, <a href="/gladz">gładź gipsowa</a>.</p>
</main>''',
 script=_H+r'''function piankaCalc(nOkna,w,h,nDrzwi,wd,hd,wyd,zap){
  const mbOkna=nOkna*2*(w+h)/100;
  const mbDrzwi=nDrzwi*(2*hd+wd)/100;
  const mb=mbOkna+mbDrzwi;
  const mbZap=mb*(1+zap/100);
  const puszki=Math.max(0,Math.ceil(mbZap/wyd-1e-9));
  return {mbOkna,mbDrzwi,mb,mbZap,puszki};
}
function licz(){
  const wyd=v("wyd");
  if(!(wyd>0)){$("wynik").innerHTML="Wpisz wydajność puszki z karty produktu, większą od zera.";return;}
  const r=piankaCalc(v("n"),v("w"),v("h"),v("nd"),v("wd"),v("hd"),wyd,v("zap"));
  $("wynik").innerHTML=`Szczelina do wypełnienia: <b>${f(r.mb,1)} mb</b> (okna ${f(r.mbOkna,1)} mb, drzwi ${f(r.mbDrzwi,1)} mb)<br>Z zapasem: <b>${f(r.mbZap,1)} mb</b><br>Puszek pianki: <b>${r.puszki} szt.</b> (po ${f(wyd,1)} mb)<div class="mut">Wynik to szacunek. Wydajność i sposób użycia sprawdź w karcie produktu. Próg drzwi się nie pianuje, więc nie jest liczony.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['siatka']=dict(title='Siatka pod tynk: ile rolek kupić',
 desc='Ile rolek siatki z włókna szklanego kupić pod tynk na ściany. Podaj wymiary pokoju, wysokość ścian i dane rolki z karty, a kalkulator policzy pasy z zakładem i zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Siatka pod tynk: ile rolek kupić</h1>
<p class="lead">Podaj wymiary pokoju, wysokość ścian i dane rolki z karty. Kalkulator policzy pasy siatki z zakładami na łączenia i liczbę rolek z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="wy">Wysokość ścian (m)</label><input id="wy" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="szer">Szerokość rolki z karty (m)</label><input id="szer" type="number" value="1" min="0.1" step="0.05"></div>
<div><label for="Dr">Długość rolki z karty (m)</label><input id="Dr" type="number" value="50" min="0.1" step="1"></div>
<div><label for="zak">Zakład między pasami (cm)</label><input id="zak" type="number" value="10" min="0" step="1"></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Pokój 4 × 3 m, wysokość 2,6 m, rolka 1 × 50 m, zakład 10 cm i zapas 10 % to przykłady. Wpisz dane z karty swojej siatki.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Pasy układamy pionowo, jeden obok drugiego, wzdłuż całego obwodu pokoju. Każdy pas zachodzi na poprzedni o zakład, więc nowego materiału przybywa na każdym pasie tylko o szerokość rolki minus zakład. Obwód dzielimy przez tę wartość, dodajemy zapas i liczymy, ile pasów zmieści się w jednej rolce. Otworów nie odejmujemy: siatkę kładzie się na całej ścianie, a przy oknach i drzwiach zostają końcówki, które pokrywa zapas.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Na narożach i przy styku z innym materiałem kładzie się dodatkowe pasy.</b> Dotyczy to na przykład styku ze ścianką z GK. Kalkulator liczy same pasy na ścianach, więc zostaw na to zapas.</div>
<div class="tip"><b>Zakład krótszy od zalecanego osłabia łączenie.</b> Pasy powinny zachodzić na siebie co najmniej tyle, ile zaleca producent. Oszczędność na zakładzie zwykle kończy się pęknięciem tynku.</div>
<div class="tip"><b>Siatkę wciska się w świeżą zaprawę.</b> Nie kładzie się jej na sucho. Potem wygładź ją pacą, bez fałd i bąbli.</div>
<div class="tip"><b>Gramatura siatki musi pasować do tynku.</b> Sprawdź w karcie systemu, jaką siatkę dać pod wybrany tynk i klej, zanim kupisz.</div>
<p>Powiązane: <a href="/tynk">tynk na ściany</a>, <a href="/gladz">gładź gipsowa</a>, <a href="/ocieplenie">ocieplenie ścian</a>.</p>
</main>''',
 script=_H+r'''function siatkaCalc(dl,sz,wy,szer,Dr,zak,zap){
  const P=2*(dl+sz);
  const we=szer-zak/100;
  const pasy0=P>0?Math.ceil(P/we-1e-9):0;
  const pasy=Math.max(0,Math.ceil(pasy0*(1+zap/100)-1e-9));
  const naRolke=Math.floor(Dr/wy+1e-9);
  const rolki=pasy===0?0:(naRolke>=1?Math.ceil(pasy/naRolke-1e-9):pasy*Math.ceil(wy/Dr-1e-9));
  return {P,we,pasy0,pasy,naRolke,rolki,kupione:rolki*Dr*szer,pole:P*wy};
}
function licz(){
  const szer=v("szer"), Dr=v("Dr"), wy=v("wy"), zak=v("zak");
  if(!(wy>0)||!(szer>0)||!(Dr>0)||!(szer*100>zak)){$("wynik").innerHTML="Wpisz wysokość ścian oraz wymiary rolki z karty, większe od zera. Zakład musi być mniejszy od szerokości rolki.";return;}
  const r=siatkaCalc(v("dl"),v("sz"),wy,szer,Dr,zak,v("zap"));
  $("wynik").innerHTML=`Obwód ścian: <b>${f(r.P,1)} m</b>, pasy bez zapasu: <b>${r.pasy0}</b><br>Pasów z zapasem: <b>${r.pasy}</b>, każdy po <b>${f(wy,2)} m</b><br>Rolek: <b>${r.rolki} szt.</b> (po ${f(Dr,0)} m × ${f(szer,2)} m)<br>Pole rolek: <b>${f(r.kupione,1)} m²</b>, pole obwodu razy wysokość: <b>${f(r.pole,1)} m²</b><div class="mut">Wynik to szacunek. Szerokość rolki, zakład i gramaturę siatki sprawdź w karcie produktu. Naroża i styki z innym materiałem liczy się osobno.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['grunt']=dict(title='Grunt pod tynk i gładź: ile litrów kupić',
 desc='Ile litrów gruntu kupić na ściany i sufit przed tynkiem, gładzią lub tapetą. Podaj wymiary pokoju, zużycie z karty i liczbę warstw, a kalkulator policzy kanistry z zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Grunt pod tynk i gładź: ile litrów kupić</h1>
<p class="lead">Podaj wymiary pokoju, okna i drzwi oraz zużycie gruntu z karty. Kalkulator policzy litry na ściany, a jeśli chcesz, także na sufit, i liczbę kanistrów z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pokoju (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pokoju (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="wy">Wysokość ścian (m)</label><input id="wy" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="otw">Okna i drzwi (m²)</label><input id="otw" type="number" value="3" min="0" step="0.1"></div>
<div><label for="suf">Dolicz sufit?</label><select id="suf"><option value="tak" selected>Tak, ściany i sufit</option><option value="nie">Nie, same ściany</option></select></div>
<div><label for="zuz">Zużycie z karty (l na m² na warstwę)</label><input id="zuz" type="number" value="0.15" min="0" step="0.01"></div>
<div><label for="war">Liczba warstw</label><select id="war"><option value="1" selected>1</option><option value="2">2</option></select></div>
<div><label for="poj">Pojemność kanistra (l)</label><select id="poj"><option value="5">5</option><option value="10" selected>10</option><option value="20">20</option></select></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Pokój 4 × 3 m, wysokość 2,6 m, zużycie 0,15 l na m² na warstwę i kanister 10 l to przykłady. Wpisz zużycie z karty swojego gruntu, bo zależy od podłoża i rozcieńczenia.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnia ścian to obwód pokoju razy wysokość, minus okna i drzwi. Jeśli zaznaczysz sufit, dodajemy go w całości, bo grunt idzie na całą powierzchnię. Litry to powierzchnia razy zużycie z karty razy liczba warstw, z zapasem. Kanistry liczymy w górę.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Grunt dobiera się do podłoża, a nie do wykończenia.</b> Chłonny bloczek i gładki beton wymagają innych gruntów. Ten sam grunt pod tynk i pod tapetę nie zawsze się nadaje.</div>
<div class="tip"><b>Rozcieńczenie zmienia zużycie.</b> Gęstszy grunt kryje mniej, a rozcieńczony wsiąka szybciej. Stosuj proporcje z karty, a nie na oko.</div>
<div class="tip"><b>Nałożenie tynku na mokry grunt osłabia przyczepność.</b> Czas schnięcia podaje karta, a w zimnym lub wilgotnym pomieszczeniu bywa dłuższy.</div>
<div class="tip"><b>Grunt wzmacnia podłoże, ale nie zastępuje izolacji.</b> Nie zastąpi hydroizolacji ani paroizolacji, więc ich nie pomijaj.</div>
<p>Powiązane: <a href="/tynk">tynk na ściany</a>, <a href="/gladz">gładź gipsowa</a>, <a href="/tapety">tapety</a>.</p>
</main>''',
 script=_H+r'''function gruntCalc(dl,sz,wy,otw,suf,zuz,war,zap,poj){
  const sc=Math.max(0,2*(dl+sz)*wy-otw);
  const sufit=suf?dl*sz:0;
  const A=sc+sufit;
  const litry=A*zuz*war*(1+zap/100);
  const kanistry=litry>0?Math.ceil(litry/poj-1e-9):0;
  return {sc,sufit,A,litry,kanistry};
}
function licz(){
  const zuz=v("zuz"), poj=+$("poj").value;
  if(!(zuz>0)){$("wynik").innerHTML="Wpisz zużycie gruntu z karty produktu, większe od zera.";return;}
  const war=+$("war").value, suf=$("suf").value==="tak";
  const r=gruntCalc(v("dl"),v("sz"),v("wy"),v("otw"),suf,zuz,war,v("zap"),poj);
  $("wynik").innerHTML=`Powierzchnia ścian: <b>${f(r.sc,1)} m²</b>${suf?`<br>Sufit: <b>${f(r.sufit,1)} m²</b>`:""}<br>Gruntu z zapasem: <b>${f(r.litry,1)} l</b> (${war} ${war===1?"warstwa":"warstwy"})<br>Kanistry po ${poj} l: <b>${r.kanistry} szt.</b><div class="mut">Wynik to szacunek. Zużycie i czas schnięcia sprawdź w karcie produktu. Ościeży i wnęk kalkulator nie liczy.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['farba-elewacyjna']=dict(title='Farba elewacyjna: ile litrów na elewację',
 desc='Ile litrów farby elewacyjnej kupić na dom. Podaj wymiary budynku, okna i drzwi oraz zużycie z karty, a kalkulator policzy litry z zapasem i liczbę wiader.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Farba elewacyjna: ile litrów na elewację</h1>
<p class="lead">Podaj wymiary budynku, wysokość elewacji i okna z drzwiami oraz zużycie farby z karty. Kalkulator policzy litry z zapasem i liczbę wiader.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość budynku (m)</label><input id="dl" type="number" value="10" min="0" step="0.1"></div>
<div><label for="sz">Szerokość budynku (m)</label><input id="sz" type="number" value="8" min="0" step="0.1"></div>
<div><label for="wy">Wysokość elewacji (m)</label><input id="wy" type="number" value="6" min="0" step="0.1"></div>
<div><label for="otw">Okna i drzwi (m²)</label><input id="otw" type="number" value="30" min="0" step="0.1"></div>
<div><label for="dod">Dodatkowe powierzchnie, np. szczyty (m²)</label><input id="dod" type="number" value="0" min="0" step="0.1"></div>
<div><label for="zuz">Zużycie z karty (l na m² na warstwę)</label><input id="zuz" type="number" value="0.2" min="0" step="0.01"></div>
<div><label for="war">Liczba warstw</label><select id="war"><option value="1">1</option><option value="2" selected>2</option></select></div>
<div><label for="poj">Pojemność wiadra (l)</label><select id="poj"><option value="5">5</option><option value="10" selected>10</option><option value="15">15</option></select></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Budynek 10 × 8 m, elewacja 6 m, okna i drzwi 30 m², zużycie 0,2 l na m² na warstwę i dwie warstwy to przykłady. Wpisz zużycie z karty swojej farby, bo zależy od podłoża i faktury tynku.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Obwód budynku mnożymy przez wysokość elewacji i odejmujemy okna i drzwi. Dodajemy powierzchnie, których nie ujmuje obwód, na przykład szczyty. Litry to powierzchnia razy zużycie z karty razy liczba warstw, z zapasem. Wiadra liczymy w górę.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Na elewację bierz farbę do elewacji.</b> Farba wnętrzowa nie znosi deszczu ani promieniowania UV. Sprawdź oznaczenie na karcie produktu, zanim kupisz.</div>
<div class="tip"><b>Wilgotny tynk łuszczy farbę.</b> Przed malowaniem sprawdź wilgotność podłoża i zagruntuj je zgodnie z kartą.</div>
<div class="tip"><b>Chropowaty tynk zjada więcej farby.</b> Zużycie z karty dotyczy zwykle gładkiego podłoża. Na strukturalnym tynku zostaw większy zapas.</div>
<div class="tip"><b>Pogoda decyduje o terminie.</b> Farba źle schnie przy mrozie, w pełnym słońcu i przy dużej wilgotności. Zakres temperatur podaje karta produktu.</div>
<p>Powiązane: <a href="/malowanie">malowanie: ile farby</a>, <a href="/tynk">tynk na ściany</a>, <a href="/grunt">grunt pod tynk i gładź</a>.</p>
</main>''',
 script=_H+r'''function farbaCalc(dl,sz,wy,otw,dod,zuz,war,zap,poj){
  const sc=Math.max(0,2*(dl+sz)*wy-otw);
  const A=sc+dod;
  const litry=A*zuz*war*(1+zap/100);
  const wiadra=litry>0?Math.ceil(litry/poj-1e-9):0;
  return {sc,A,litry,wiadra};
}
function licz(){
  const zuz=v("zuz"), poj=+$("poj").value;
  if(!(zuz>0)){$("wynik").innerHTML="Wpisz zużycie farby z karty produktu, większe od zera.";return;}
  const war=+$("war").value;
  const r=farbaCalc(v("dl"),v("sz"),v("wy"),v("otw"),v("dod"),zuz,war,v("zap"),poj);
  $("wynik").innerHTML=`Powierzchnia elewacji netto: <b>${f(r.A,1)} m²</b><br>Farby z zapasem: <b>${f(r.litry,1)} l</b> (${war} ${war===1?"warstwa":"warstwy"})<br>Wiader po ${poj} l: <b>${r.wiadra} szt.</b><div class="mut">Wynik to szacunek. Zużycie, sposób nakładania i zakres temperatur sprawdź w karcie produktu. Partię farby kupuj jednorazowo, bo odcienie mogą się różnić.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['styropian-podloga']=dict(title='Styropian pod podłogę: ile płyt kupić',
 desc='Ile płyt izolacji pod podłogę kupić. Podaj wymiary pomieszczenia, wymiar płyty z karty i grubość z projektu, a kalkulator policzy płyty z zapasem i objętość.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Styropian pod podłogę: ile płyt kupić</h1>
<p class="lead">Podaj wymiary pomieszczenia, wymiar płyty z karty i grubość warstwy z projektu. Kalkulator policzy płyty z zapasem oraz objętość izolacji.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość pomieszczenia (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Szerokość pomieszczenia (m)</label><input id="sz" type="number" value="3" min="0" step="0.1"></div>
<div><label for="dlp">Długość płyty z karty (m)</label><input id="dlp" type="number" value="1.2" min="0.1" step="0.01"></div>
<div><label for="szp">Szerokość płyty z karty (m)</label><input id="szp" type="number" value="0.6" min="0.1" step="0.01"></div>
<div><label for="gr">Grubość izolacji z projektu (cm)</label><input id="gr" type="number" value="10" min="0" step="1"></div>
<div><label for="zap">Zapas na docinki (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Pokój 4 × 3 m, płyty 1,2 × 0,6 m, grubość 10 cm i zapas 10 % to przykłady. Wymiar płyty i grubość wpisz z karty produktu i projektu.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Płyty liczymy z powierzchni podłogi: długość razy szerokość pomieszczenia. Dodajemy zapas na docinki przy ścianach i na otwory. Liczbę płyt zaokrąglamy w górę, z płyty z karty. Objętość to powierzchnia razy grubość, bez zapasu.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Płyty pod podłogę muszą mieć większą wytrzymałość niż na ściany.</b> Na podłodze stoją meble i ludzie. Sprawdź oznaczenie na karcie, zanim kupisz.</div>
<div class="tip"><b>Każda szpara to mostek cieplny.</b> Krawędzie płyt dociśnij do siebie, a większe szczeliny wypełnij. Szpary obniżają efekt izolacji.</div>
<div class="tip"><b>Na izolację kładzie się folię.</b> Dzięki temu mokra wylewka nie wsiąka w szczeliny między płytami. Folię dolicz osobno.</div>
<div class="tip"><b>Grubość bierz z projektu.</b> Od niej zależy, czy podłoga spełni wymagania cieplne. Nie wybieraj grubości tylko z tego, co jest w sklepie.</div>
<p>Powiązane: <a href="/wylewka">wylewka</a>, <a href="/ocieplenie">ocieplenie ścian</a>, <a href="/folia">folia paroizolacyjna</a>.</p>
</main>''',
 script=_H+r'''function podlogaCalc(dl,sz,dlp,szp,gr,zap){
  const A=dl*sz;
  const m2=A*(1+zap/100);
  const plyty=A>0?Math.ceil(m2/(dlp*szp)-1e-9):0;
  return {A,m2,plyty,kupione:plyty*dlp*szp,objetosc:A*gr/100};
}
function licz(){
  const dlp=v("dlp"), szp=v("szp");
  if(!(dlp>0)||!(szp>0)){$("wynik").innerHTML="Wpisz wymiary płyty z karty produktu, większe od zera.";return;}
  const r=podlogaCalc(v("dl"),v("sz"),dlp,szp,v("gr"),v("zap"));
  $("wynik").innerHTML=`Powierzchnia podłogi: <b>${f(r.A,2)} m²</b><br>Z zapasem: <b>${f(r.m2,2)} m²</b><br>Płyt: <b>${r.plyty} szt.</b> (po ${f(dlp,2)} × ${f(szp,2)} m, pole ${f(r.kupione,2)} m²)<br>Objętość izolacji: <b>${f(r.objetosc,2)} m³</b><div class="mut">Wynik to szacunek. Wymiar płyty, wytrzymałość na ściskanie i grubość sprawdź w karcie i projekcie. Folię i taśmy liczy się osobno.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['drenaz']=dict(title='Drenaż opaskowy: ile rury i żwiru kupić',
 desc='Ile rury drenażowej i żwiru kupić na drenaż wokół budynku. Podaj wymiary budynku, szerokość wykopu i grubość żwiru, a kalkulator policzy metry rury, odcinki z karty i objętość żwiru.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Drenaż opaskowy: ile rury i żwiru kupić</h1>
<p class="lead">Podaj wymiary budynku, szerokość wykopu i grubość warstwy żwiru. Kalkulator policzy metry rury, odcinki z karty i objętość żwiru wokół domu.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość budynku (m)</label><input id="dl" type="number" value="10" min="0" step="0.1"></div>
<div><label for="sz">Szerokość budynku (m)</label><input id="sz" type="number" value="8" min="0" step="0.1"></div>
<div><label for="szer">Szerokość wykopu z żwirem (m)</label><input id="szer" type="number" value="0.4" min="0" step="0.05"></div>
<div><label for="wys">Grubość warstwy żwiru pod i nad rurą (m)</label><input id="wys" type="number" value="0.3" min="0" step="0.05"></div>
<div><label for="dlr">Długość odcinka rury z karty (m)</label><input id="dlr" type="number" value="6" min="0.1" step="0.5"></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Budynek 10 × 8 m, wykop 0,4 m, warstwa żwiru 0,3 m, odcinek rury 6 m i zapas 10 % to przykłady. Wymiary wykopu i odcinek rury wpisz z projektu i karty produktu.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Obwód budynku to dwa razy suma długości i szerokości. Rurę liczymy na cały obwód z zapasem, a potem dzielimy na odcinki z karty i zaokrąglamy w górę. Żwir to obwód razy szerokość wykopu razy grubość warstwy, z tym samym zapasem.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Rura musi mieć spadek.</b> Leżąca płasko rura zostawia wodę w sobie i zamula się. Spadek ustala projekt, więc sprawdź go przed zasypaniem.</div>
<div class="tip"><b>Rurę układa się w żwirze, nie w ziemi.</b> Żwir przepuszcza wodę, a gruntowa glina zatyka otwory rury.</div>
<div class="tip"><b>Drenaż musi mieć dokąd odpływać.</b> Woda idzie do studzienki, zbiornika albo odbiornika zgodnie z projektem. Rura zakończona w gruncie nic nie odprowadzi.</div>
<div class="tip"><b>Żwir owija się geowłókniną.</b> Dzięki temu drobny piasek nie zapycha rury. Geowłókninę dolicz osobno.</div>
<p>Powiązane: <a href="/hydroizolacja-fundamentow">hydroizolacja fundamentów</a>, <a href="/wykop">ziemia z wykopu</a>, <a href="/lawy-czy-plyta">ławy czy płyta</a>.</p>
</main>''',
 script=_H+r'''function drenazCalc(dl,sz,szer,wys,dlr,zap){
  const P=2*(dl+sz);
  const rura=P*(1+zap/100);
  const odcinki=P>0?Math.ceil(rura/dlr-1e-9):0;
  const zwir=P*szer*wys*(1+zap/100);
  return {P,rura,odcinki,zwir};
}
function licz(){
  const dlr=v("dlr");
  if(!(dlr>0)){$("wynik").innerHTML="Wpisz długość odcinka rury z karty produktu, większą od zera.";return;}
  const r=drenazCalc(v("dl"),v("sz"),v("szer"),v("wys"),dlr,v("zap"));
  $("wynik").innerHTML=`Obwód budynku: <b>${f(r.P,1)} m</b><br>Rura z zapasem: <b>${f(r.rura,1)} mb</b><br>Odcinków rury: <b>${r.odcinki} szt.</b> (po ${f(dlr,1)} m)<br>Żwir z zapasem: <b>${f(r.zwir,2)} m³</b><div class="mut">Wynik to szacunek. Spadek, średnicę rury i sposób odprowadzenia wody sprawdź w projekcie. Geowłókninę liczy się osobno.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['silikon']=dict(title='Silikon do okien i drzwi: ile tub kupić',
 desc='Ile tub silikonu kupić do uszczelnienia okien i drzwi. Podaj wymiary otworów i wydajność tuby z karty, a kalkulator policzy długość spoiny z zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Silikon do okien i drzwi: ile tub kupić</h1>
<p class="lead">Podaj liczbę okien i drzwi oraz ich wymiary. Kalkulator policzy długość spoiny do wypełnienia i liczbę tub z zapasem.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="n">Liczba okien (szt.)</label><input id="n" type="number" value="6" min="0" step="1"></div>
<div><label for="w">Szerokość okna z ramą (cm)</label><input id="w" type="number" value="120" min="0" step="1"></div>
<div><label for="h">Wysokość okna z ramą (cm)</label><input id="h" type="number" value="150" min="0" step="1"></div>
<div><label for="nd">Liczba drzwi (szt.)</label><input id="nd" type="number" value="1" min="0" step="1"></div>
<div><label for="wd">Szerokość drzwi z ościeżnicą (cm)</label><input id="wd" type="number" value="90" min="0" step="1"></div>
<div><label for="hd">Wysokość drzwi z ościeżnicą (cm)</label><input id="hd" type="number" value="210" min="0" step="1"></div>
<div><label for="wyd">Wydajność tuby z karty (mb spoiny)</label><input id="wyd" type="number" value="6" min="0.1" step="0.5"></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Okna 120 × 150 cm, drzwi 90 × 210 cm, tuba 6 mb i zapas 10 % to przykłady. Wydajność podaj z karty swojego silikonu, bo zależy od grubości spoiny.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Spoina przy oknie biegnie dookoła ościeżnicy, więc to dwie szerokości plus dwie wysokości. Drzwi liczymy bez progu przy podłodze, czyli dwie wysokości i szerokość. Długość spoiny mnożymy przez zapas, a tuby liczymy w górę według wydajności z karty.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Silikon nie zastępuje taśm i pianki.</b> Taśmy i piankę montażową wykonuje się przed silikonem, bo każda warstwa ma inną rolę.</div>
<div class="tip"><b>Pod farbę nie bierz silikonu.</b> Silikonu nie da się przemalować. Jeśli spoina ma być malowana, wybierz kit akrylowy, który farbę przyjmie.</div>
<div class="tip"><b>Spoina musi być sucha i odtłuszczona.</b> Na mokrym, zakurzonym lub tłustym podłożu silikon nie przyczepi się. Sprawdź w karcie, czy nadaje się do materiału ościeżnicy: PVC, drewna czy metalu.</div>
<div class="tip"><b>Gruba spoina zużywa tubę szybciej.</b> Ścięcie końcówki ustala grubość spoiny. Szeroka spoina zjada silikon szybciej, niż wskazuje wydajność z karty.</div>
<p>Powiązane: <a href="/pianka">pianka montażowa</a>, <a href="/folia">folia paroizolacyjna</a>, <a href="/parapety">parapety</a>.</p>
</main>''',
 script=_H+r'''function silikonCalc(nOkna,w,h,nDrzwi,wd,hd,wyd,zap){
  const mbOkna=nOkna*2*(w+h)/100;
  const mbDrzwi=nDrzwi*(2*hd+wd)/100;
  const mb=mbOkna+mbDrzwi;
  const mbZap=mb*(1+zap/100);
  const tuby=Math.max(0,Math.ceil(mbZap/wyd-1e-9));
  return {mbOkna,mbDrzwi,mb,mbZap,tuby};
}
function licz(){
  const wyd=v("wyd");
  if(!(wyd>0)){$("wynik").innerHTML="Wpisz wydajność tuby z karty produktu, większą od zera.";return;}
  const r=silikonCalc(v("n"),v("w"),v("h"),v("nd"),v("wd"),v("hd"),wyd,v("zap"));
  $("wynik").innerHTML=`Spoina do uszczelnienia: <b>${f(r.mb,1)} mb</b> (okna ${f(r.mbOkna,1)} mb, drzwi ${f(r.mbDrzwi,1)} mb)<br>Z zapasem: <b>${f(r.mbZap,1)} mb</b><br>Tub silikonu: <b>${r.tuby} szt.</b> (po ${f(wyd,1)} mb)<div class="mut">Wynik to szacunek. Wydajność i zakres temperatur sprawdź w karcie produktu. Próg drzwi nie jest uszczelniany, więc nie jest liczony.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['wkrety-gk']=dict(title='Wkręty do płyt GK: ile opakowań kupić',
 desc='Ile wkrętów i opakowań kupić do płyt gipsowo-kartonowych na ściankę lub sufit. Podaj wymiary, rozstaw profili i wkrętów z karty, a kalkulator policzy wkręty z zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Wkręty do płyt GK: ile opakowań kupić</h1>
<p class="lead">Podaj wymiary płyt, rozstaw profili i wkrętów z karty systemu. Kalkulator policzy wkręty na całą powierzchnię z zapasem i liczbę opakowań.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="dl">Długość ścianki lub sufitu (m)</label><input id="dl" type="number" value="4" min="0" step="0.1"></div>
<div><label for="sz">Wysokość ścianki lub szerokość sufitu (m)</label><input id="sz" type="number" value="2.6" min="0" step="0.1"></div>
<div><label for="rp">Rozstaw profili (cm)</label><input id="rp" type="number" value="60" min="1" step="1"></div>
<div><label for="rw">Rozstaw wkrętów wzdłuż profilu (cm)</label><input id="rw" type="number" value="25" min="1" step="1"></div>
<div><label for="opak">Wkrętów w opakowaniu (szt.)</label><input id="opak" type="number" value="250" min="1" step="1"></div>
<div><label for="zap">Zapas (%)</label><input id="zap" type="number" value="10" min="0" step="1"></div>
</div>
<p class="mut">Ścianka 4 × 2,6 m, profile co 60 cm, wkręty co 25 cm, opakowanie 250 szt. i zapas 10 % to przykłady. Rozstawy i liczbę wkrętów w opakowaniu podaj z karty swojego systemu.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Powierzchnię liczymy jako długość razy wysokość ścianki albo długość razy szerokość sufitu. Na metrze kwadratowym jest tyle profili, ile mieści się na metrze, a na każdym profilu tyle wkrętów, ile mieści się na metrze profilu. Wkręty na całość mnożymy przez zapas, a opakowania liczymy w górę.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Wkręt trzyma tylko w profilu.</b> Jeśli pod płytą nie ma profilu, wkręt wyrywa karton i nic nie trzyma. Przed wkręcaniem sprawdź, czy każdy wkręt trafia w profil.</div>
<div class="tip"><b>Głębokość wkręcania ma znaczenie.</b> Wkręt wkręcony za głęboko rozrywa karton. Wkręt zostawiony nad płytą nie trzyma. Ustaw wkrętarkę tak, żeby łeb wszedł lekko pod powierzchnię.</div>
<div class="tip"><b>Przy krawędziach płyty wkrętów jest więcej.</b> Wkręca się je gęściej niż w polu. Kalkulator liczy jeden rozstaw, więc krawędzie zostaw w zapasie.</div>
<div class="tip"><b>Długość wkrętu dobiera się do płyty i profilu.</b> Za krótki nie złapie profilu, a za długi może przejść na drugą stronę ścianki. Typ i długość wybierz wg karty systemu.</div>
<p>Powiązane: <a href="/sufit-gk">sufit z płyt GK</a>, <a href="/sciana-dzialowa">ścianka z płyt GK</a>, <a href="/gladz">gładź gipsowa</a>.</p>
</main>''',
 script=_H+r'''function wkretyCalc(dl,sz,rp,rw,opak,zap){
  const pole=dl*sz;
  const naM2=(100/rp)*(100/rw);
  const wkrety=pole>0?Math.max(0,Math.ceil(pole*naM2*(1+zap/100)-1e-9)):0;
  const opakowania=wkrety>0?Math.ceil(wkrety/opak-1e-9):0;
  return {pole,naM2,wkrety,opakowania};
}
function licz(){
  const rp=v("rp"), rw=v("rw"), opak=v("opak");
  if(!(rp>0)||!(rw>0)||!(opak>0)){$("wynik").innerHTML="Wpisz rozstawy i liczbę wkrętów w opakowaniu z karty, większe od zera.";return;}
  const r=wkretyCalc(v("dl"),v("sz"),rp,rw,opak,v("zap"));
  $("wynik").innerHTML=`Powierzchnia płyt: <b>${f(r.pole,2)} m²</b><br>Wkrętów na m²: <b>${f(r.naM2,1)} szt.</b><br>Wkrętów z zapasem: <b>${r.wkrety} szt.</b><br>Opakowań: <b>${r.opakowania} szt.</b> (po ${f(opak,0)} szt.)<div class="mut">Wynik to szacunek. Rozstawy i liczbę wkrętów sprawdź w karcie systemu. Wkręty do profili obwodowych, wieszaki i krawędzie liczy się osobno.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)

CALC5['krokwie']=dict(title='Krokwie dachowe: jaka długość i ile sztuk',
 desc='Jaka długość krokwi po skosie i ile sztuk kupić na dach dwuspadowy. Podaj szerokość budynku, kąt nachylenia, wysięg okapu i rozstaw, a kalkulator policzy metry z zapasem.',
 main=r'''<main class="wrap">
<div class="crumbs"><a href="/">Budlicz</a> › Kalkulatory</div>
<h1>Krokwie dachowe: jaka długość i ile sztuk</h1>
<p class="lead">Podaj szerokość budynku, kąt nachylenia połaci i wysięg okapu. Kalkulator policzy długość jednej krokwi po skosie oraz liczbę sztuk na dach dwuspadowy.</p>
<section class="calc"><div class="panel">
<div class="grid">
<div><label for="rozp">Szerokość budynku, rozpiętość dachu (m)</label><input id="rozp" type="number" value="8" min="0" step="0.1"></div>
<div><label for="kat">Kąt nachylenia połaci (stopnie)</label><input id="kat" type="number" value="35" min="1" max="89" step="1"></div>
<div><label for="okap">Wysięg okapu poziomo (m)</label><input id="okap" type="number" value="0.6" min="0" step="0.05"></div>
<div><label for="dl">Długość budynku (m)</label><input id="dl" type="number" value="10" min="0" step="0.1"></div>
<div><label for="rozst">Rozstaw krokwi (m)</label><input id="rozst" type="number" value="0.8" min="0.1" step="0.05"></div>
<div><label for="zap">Zapas na krokiew (cm)</label><input id="zap" type="number" value="30" min="0" step="1"></div>
</div>
<p class="mut">Szerokość 8 m, kąt 35 stopni, okap 0,6 m, długość 10 m, rozstaw 0,8 m i zapas 30 cm to przykłady. Wpisz wymiary ze swojego projektu.</p>
</div>
<div class="out" id="wynik" aria-live="polite"></div></section>
<h2>Jak liczymy</h2>
<p>Krokiew biegnie od kalenicy do okapu po skosie. Odległość w poziomie to połowa szerokości budynku plus wysięg okapu. Długość po skosie to ta odległość podzielona przez cosinus kąta nachylenia. Par krokwi jest tyle, ile rozstawów mieści się na długości budynku, plus jedna. Każda para to dwie krokwie, po jednej na każdej połaci.</p>
<h2>Na czym ludzie się mylą</h2>
<div class="tip"><b>Kąt to stopnie, nie procenty.</b> Spadek 30 % to około 17 stopni, a nie 30. Pomylenie tych dwóch wartości daje krokwie za krótkie albo za długie.</div>
<div class="tip"><b>Krokiew mierzy się po skosie.</b> Cięcie po poziomie daje sztukę, która nie dojdzie ani do kalenicy, ani do okapu.</div>
<div class="tip"><b>Końce krokwi zależą od oparcia.</b> Przy kalenicy i murłacie krokiew przycina się na miejscu. Zapas w centymetrach zostaw właśnie na to dopasowanie.</div>
<div class="tip"><b>Przekrój i rozstaw ustala projekt.</b> Kalkulator liczy długość i liczbę sztuk. Wiążący jest projekt konstrukcyjny, który określa przekrój, rozstaw i sposób oparcia.</div>
<p>Powiązane: <a href="/dach">dach</a>, <a href="/welna-strop">wełna na strop poddasza</a>, <a href="/folia">folia paroizolacyjna</a>.</p>
</main>''',
 script=_H+r'''function krokwieCalc(rozp,kat,okap,L,rozst,zapCm){
  const rad=kat*Math.PI/180;
  const poziomo=rozp/2+okap;
  const dl=poziomo/Math.cos(rad);
  const dlZap=dl+zapCm/100;
  const pary=L>0?Math.floor(L/rozst+1e-9)+1:0;
  const sztuk=2*pary;
  const mb=sztuk*dlZap;
  return {poziomo,dl,dlZap,pary,sztuk,mb};
}
function licz(){
  const kat=v("kat"), rozst=v("rozst");
  if(!(kat>0&&kat<90)||!(rozst>0)){$("wynik").innerHTML="Wpisz kąt nachylenia od 1 do 89 stopni i rozstaw krokwi większy od zera.";return;}
  const r=krokwieCalc(v("rozp"),kat,v("okap"),v("dl"),rozst,v("zap"));
  $("wynik").innerHTML=`Długość krokwi po skosie: <b>${f(r.dl,2)} m</b><br>Z zapasem: <b>${f(r.dlZap,2)} m</b><br>Par krokwi: <b>${r.pary}</b>, sztuk łącznie: <b>${r.sztuk} szt.</b><br>Metrów bieżących: <b>${f(r.mb,1)} m</b><div class="mut">Wynik to szacunek. Przekrój, rozstaw i oparcie krokwi określa projekt konstrukcyjny, który jest wiążący.</div>`;
}
document.querySelector("section.calc").addEventListener("input",licz);
document.querySelector("section.calc").addEventListener("change",licz);
licz();'''
)
