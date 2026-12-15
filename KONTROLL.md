# CI kontrollimine

| Katse | Oodatav tulemus | Tegelik tulemus | Selgitus |
|-------|-----------------|-----------------|----------|
| Korrektne programm | Läbib (roheline) | Läbis (roheline) | Kood on süntaktiliselt korrektne ja käivitub vigadeta. |
| Süntaksiviga | Ebaõnnestub (punane) | Ebaõnnestus (punane) | CI peatus juba süntaksi kontrolli sammus (`SyntaxError: expected ':'`), rakenduse käivitamiseni (`Run application`) ei jõutud. |
| Käitusaegne viga | Ebaõnnestub (punane) | Ebaõnnestus (punane) | Süntaksikontroll läbiti, kuid rakenduse käivitamisel tekkis `ZeroDivisionError: division by zero`. |
| Loogikaviga | Ebaõnnestub (punane) | Läbis (roheline) | Kood käivitus veatult ja väljastas vale tulemuse (`9` mitte `20`). Ilma testideta CI loogikavigu ei tuvasta. |

## Järeldused

1. **Milliseid vigu suudab meie CI tuvastada?**
   Meie praegune CI suudab tuvastada süntaksivigu (`SyntaxError`) ja käitusaegseid vigu (*runtime errors*, nt `ZeroDivisionError`), mis põhjustavad programmi kokkujooksmise käivitamisel.

2. **Milliseid vigu meie CI veel ei tuvasta?**
   CI ei tuvasta loogikavigu, kus programm töötab tehniliselt vigadeta, kuid arvutab või käitub valesti (nt vale valem pindala arvutamisel).

3. **Miks on vaja üksusteste?**
   Üksusteste (*unit tests*) on vaja selleks, et automaatselt kontrollida koodi loogikat ja veenduda, et funktsioonid tagastavad konkreetsete sisendite korral täpselt oodatud tulemuse.