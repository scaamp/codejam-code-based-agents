# Postęp warsztatu CodeJam

Ścieżka Python-LangGraph.

## Status zadań

| Zadanie | Status | Notatki |
| --- | --- | --- |
| [01 – Konfiguracja środowiska](exercises/Python-LangGraph/01-setup-dev-space.md) | Zakończone | Plik `.env` jest przygotowany, biblioteki Pythona są zainstalowane. |
| [02 – Budowa podstawowego agenta](exercises/Python-LangGraph/02-build-a-basic-agent.md) | Zakończone | Agent uruchomił się z SAP Generative AI Hub i wygenerował raport rzeczoznawcy. |
| [03 – Dodanie pierwszego narzędzia](exercises/Python-LangGraph/03-add-your-first-tool.md) | Zakończone | SAP RPT-1 zwrócił predykcje, a agent wygenerował raport. Raport błędnie opisał ART_007 jako biżuterię, choć w danych wejściowych jest obrazem. |
| [04 – Budowa systemu wieloagentowego](exercises/Python-LangGraph/04-building-multi-agent-system.md) | Zakończone | Wszystkie trzy węzły wykonały się w kolejności. Analityk użył zastępczej funkcji Grounding, a detektyw zgłosił brak dowodów. Raport końcowy pominął ART_007 w sumie wycen. |
| [05 – Integracja Grounding Service](exercises/Python-LangGraph/05-add-the-grounding-service.md) | Zakończone | Uruchomienie z `--trace` potwierdziło działanie wspólnego pipeline’u CodeJam. Analiza pobrała dowody dla wszystkich trzech podejrzanych, a raport wskazał Sophie Dubois, cytując m.in. `SECURITY_LOG.txt`. Rzeczoznawca ponownie sklasyfikował ART_007 jako biżuterię. |
| [06 – Wyszukiwanie powiązanych przestępstw](exercises/Python-LangGraph/06-discover-connected-crimes.md) | Zakończone | Sonar Pro zwrócił raport. Wyszukiwanie publiczne nie potwierdziło powiązań podejrzanych z kradzieżą, a odwołania do Europolu nie zawierały adresów URL. |
| [07 – Rozwiązanie sprawy](exercises/Python-LangGraph/07-solve-the-crime.md) | Wymaga korekty wyceny | Lokalny przebieg z `--trace` wykonał wszystkie cztery węzły i zakończył się kodem 0. Raport wskazał Sophie Dubois i prawdopodobnego wspólnika Viktora Petrova. Podstawą były log alarmu i rejestr połączeń. |
| [08 – Wdrożenie na Cloud Foundry](exercises/Python-LangGraph/08-deploy-agent-to-cf.md) | Zakończone | `/health` i karta agenta zwróciły HTTP 200. Wywołanie A2A zakończyło się statusem `completed` i zwróciło artefakt `investigation_result`. |
| [09 – Integracja z SAP Joule](exercises/Python-LangGraph/09-integrate-agent-into-joule.md) | Zakończone | Potwierdzono wdrożenie `investigator_assistant_031` z `investigator_capability` w wersji 1.0.0. Test w kliencie Joule wyświetlił raport śledztwa i poprawnie opisał wpłatę 50 000 USD na konto Sophie. |
| [10 – Zabezpieczenie agenta przez XSUAA](exercises/Python-LangGraph/10-secure-the-agent.md) | Zakończone | Odtworzono instancję XSUAA i klucz serwisowy, po czym ponownie wdrożono agenta na Cloud Foundry. Wywołanie A2A z nowym tokenem ze scope `.run` zwróciło HTTP 200 i status `completed`, a bez tokena HTTP 401. `/health` i karta agenta zwróciły HTTP 200 bez tokena. Odpowiedź HTTP 403 dla tokena bez wymaganego scope sprawdzono lokalnie z symulowaną walidacją. Test w Joule z nowymi danymi OAuth w destynacji `INVESTIGATOR_AGENT_031` zwrócił raport śledztwa. Log Cloud Foundry potwierdził HTTP 200 dla wywołania z Joule. |

### Wycena do weryfikacji

Raport lokalny pominął sumę, A2A podało 87 880 894 USD, a Joule 87 880 434 USD. Raporty nie wykazały, które pozycje inwentarza faktycznie skradziono. Rzeczoznawca opisał obraz `ART_007` jako biżuterię i podał dla `ART_009` 27 595 564 USD, podczas gdy dane wejściowe zawierają wartość 35 000 000 USD.

## Notatki robocze

- Opcja `--trace` w `main.py` drukuje diagram Mermaid z definicji grafu i pokazuje, które pola stanu zaktualizował każdy węzeł.
- Każde uruchomienie `main.py` odświeża [diagram grafu](project/Python-LangGraph/starter-project/investigator_graph.md) do podglądu Markdown w VS Code.
- Obraz SVG do bezpośredniego otwarcia w edytorze: [diagram grafu](project/Python-LangGraph/starter-project/investigator_graph.svg).

Po każdym ćwiczeniu aktualizujemy status i zapisujemy istotne decyzje, wyniki uruchomień oraz napotkane problemy.
Każdą zmianę zapisujemy w obu wersjach językowych. [Wersja angielska](STATUS.en.md)
