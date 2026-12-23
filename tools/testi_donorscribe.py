# -*- coding: utf-8 -*-
"""Testi in 5 lingue per /software/donorscribe e /dona.
Italiano = testi ChatGPT (11/12/2026). EN/FR/DE/ES = traduzione redazionale, NON validata da madrelingua/legali."""
IBAN = "IT53V3688801600100000106350"
IBAN_SP = "IT53 V368 8801 6001 0000 0106 350"
CF = "93018390182"
MAIL = "donorscribe.licenza@ilfuturoeditutti.it"
HOLDER = "Il Futuro è di Tutti APS-ETS"

LANGS = ["it", "en", "fr", "de", "es"]
LOCALE = {"it": "it_IT", "en": "en_GB", "fr": "fr_FR", "de": "de_DE", "es": "es_ES"}
NAMES = {"it": "Italiano", "en": "English", "fr": "Français", "de": "Deutsch", "es": "Español"}

T = {
"it": dict(
 skip="Vai al contenuto", lang_label="Lingua", nav_ds="DonorScribe", nav_donate="Dona", nav_support="Sostienici",
 ds_title="DonorScribe | Il Futuro è di Tutti APS-ETS",
 ds_desc="DonorScribe: lo strumento gratuito dell’associazione per trascrivere e tradurre audio e video. Richiedi la tua licenza gratuita.",
 ds_eyebrow="Strumenti digitali gratuiti", ds_h1="DonorScribe: uno strumento gratuito, pensato per essere utile.",
 ds_lead="Il Futuro è di Tutti APS-ETS mette a disposizione DonorScribe per trascrivere e tradurre registrazioni audio e video, in modo semplice e accessibile. La licenza è gratuita.",
 cta_lic="Richiedi la licenza gratuita", cta_don="Sostieni i nostri progetti",
 what_h="Che cos’è DonorScribe", what_p1="DonorScribe è un programma per il computer che aiuta a trasformare registrazioni audio e video in testo e a tradurlo. Nasce dalle esigenze dell’associazione ed è offerto gratuitamente a chi può trovarlo utile: studio, ricerca, lavoro, volontariato, accessibilità.",
 what_p2="Funziona sul tuo computer. Non carichiamo i tuoi contenuti sui nostri server.",
 lic_h="La licenza è gratuita", lic_li=["Ogni licenza consente di usare DonorScribe su un computer alla volta e può essere trasferita gratuitamente a un altro computer.","La licenza è identica per tutti, qualunque sia la tua scelta di donare o meno.","La licenza è riservata alle persone maggiorenni: i genitori possono richiederla per i figli."],
 lic_how="Come ottenerla", lic_how_p="Compila il modulo di richiesta e conferma il tuo recapito (e-mail o Telegram). Riceverai la chiave di attivazione entro 7 giorni.",
 lic_form="Modulo di richiesta: in arrivo", lic_mail="Scrivici per la licenza", lic_mail_subj="Richiesta di licenza gratuita DonorScribe",
 lic_mail_note="Se non hai né e-mail né Telegram, scrivici anche tramite una persona di fiducia:",
 pay_eyebrow="Donazione liberale", pay_h="Un dono, un futuro condiviso.", pay_intro="Scegli liberamente come sostenere i nostri progetti. La donazione è sempre volontaria e non è il prezzo della licenza.",
 bank_eyebrow="Bonifico, senza commissioni SumUp", bank_h="Dona direttamente dal tuo conto.", bank_p="Il bonifico non ha le commissioni del pagamento con carta, quindi arriva all’associazione per intero (la tua banca potrebbe applicare costi propri).",
 holder="Intestatario", iban="IBAN", cf="Codice fiscale", reason="Causale", reason_v="Donazione liberale DonorScribe", copy="Copia IBAN", copied="IBAN copiato",
 bank_note="Nella causale non scrivere dati personali. Se vuoi una ricevuta, scrivi a info@ilfuturoeditutti.it indicando la data e l’importo.",
 card_h="Oppure dona con carta", rec="Donazione consigliata", sup="Sostenitore",
 cards=[("39","Donazione consigliata","Con 39 € contribuisci a mantenere e migliorare DonorScribe, a dare respiro allo sviluppo di altri strumenti gratuiti e a finanziare i progetti dell’associazione. Grazie per aiutarci a trasformare uno strumento utile in nuove opportunità per tutti."),
        ("50","Sostenitore","Grazie per dare continuità al nostro lavoro: il tuo contributo sostiene gli strumenti gratuiti e le iniziative per le famiglie."),
        ("80","Sostenitore","Grazie per aiutarci a guardare avanti: il tuo contributo sostiene lo sviluppo di nuovi strumenti e i progetti per l’autonomia e l’inclusione."),
        ("100","Sostenitore","Grazie per credere in un futuro condiviso: il tuo contributo aiuta a dare continuità ai progetti dell’associazione, anche per il Dopo di Noi (il futuro delle persone con disabilità quando i familiari non potranno più prendersene cura).")],
 other="Altro importo", other_t="Grazie per ogni contributo, qualunque sia la somma che scegli.",
 sumup_off="Dona con SumUp: in attivazione", sumup_note="Il pagamento con carta passa da SumUp. La donazione è distinta dalla quota associativa.",
 free="La chiave è tua comunque. La licenza è gratuita e identica per tutti. L’importo consigliato non è richiesto: puoi donare una somma diversa oppure non donare.",
 sup_note="«Sostenitore» è un riconoscimento simbolico: non dà vantaggi, funzioni o qualità di socio.",
 imp_eyebrow="A cosa servono le donazioni", imp_h="Le donazioni sostengono le finalità dell’associazione.",
 imp_items=["ACCANTO: ascolto, orientamento e accompagnamento delle famiglie","Sostegno alle famiglie e supporto psicologico","Autonomia, diritti e Progetto di Vita","Dopo di Noi","Ricerca e innovazione","Tecnologia accessibile, compreso DonorScribe"],
 imp_note="Non sono fondi vincolati: ogni contributo sostiene le finalità dell’associazione nel suo insieme. Pubblicheremo risultati e rendicontazione solo con dati documentati, aggiornati ogni trimestre.",
 fiscal="Agevolazioni fiscali e ricevuta", fiscal_link="Informazioni sulla pagina Sostienici",
 do_eyebrow="Sostieni", do_title="Dona | Il Futuro è di Tutti APS-ETS", do_desc="Dona con bonifico o con carta: sostieni i progetti di Il Futuro è di Tutti APS-ETS e gli strumenti digitali gratuiti come DonorScribe.",
 do_h1="Prenditi cura con noi.", do_lead="Con il tuo contributo trasformiamo la solidarietà in risposte concrete: famiglie accompagnate, autonomia, inclusione e strumenti digitali gratuiti.",
 more="Scopri DonorScribe", member_note="La quota associativa non è una donazione liberale: vedi la pagina Sostienici.",
 f_assoc="Associazione di Promozione Sociale – Ente del Terzo Settore", f_seat="Sede legale: Pinarolo Po (PV)", f_cf="Codice fiscale", draft="Bozza non pubblicata"),
"en": dict(
 skip="Skip to content", lang_label="Language", nav_ds="DonorScribe", nav_donate="Donate", nav_support="Support us",
 ds_title="DonorScribe | Il Futuro è di Tutti APS-ETS",
 ds_desc="DonorScribe: the association’s free tool for transcribing and translating audio and video. Request your free licence.",
 ds_eyebrow="Free digital tools", ds_h1="DonorScribe: a free tool, made to be useful.",
 ds_lead="Il Futuro è di Tutti APS-ETS offers DonorScribe to transcribe and translate audio and video recordings in a simple, accessible way. The licence is free.",
 cta_lic="Request the free licence", cta_don="Support our projects",
 what_h="What is DonorScribe", what_p1="DonorScribe is a computer program that helps turn audio and video recordings into text and translate it. It grew out of the association’s own needs and is offered free of charge to anyone who may find it useful: study, research, work, volunteering, accessibility.",
 what_p2="It runs on your computer. We do not upload your content to our servers.",
 lic_h="The licence is free", lic_li=["Each licence lets you use DonorScribe on one computer at a time and can be transferred to another computer free of charge.","The licence is the same for everyone, whether or not you choose to donate.","The licence is for adults only: parents may request it on behalf of their children."],
 lic_how="How to get it", lic_how_p="Fill in the request form and confirm your contact (email or Telegram). You will receive the activation key within 7 days.",
 lic_form="Request form: coming soon", lic_mail="Write to us about the licence", lic_mail_subj="DonorScribe free licence request",
 lic_mail_note="If you have neither email nor Telegram, write to us, also through a trusted person:",
 pay_eyebrow="Voluntary donation", pay_h="A gift, a shared future.", pay_intro="Choose freely how to support our projects. Donating is always voluntary and is not the price of the licence.",
 bank_eyebrow="Bank transfer, no SumUp fees", bank_h="Give directly from your account.", bank_p="A bank transfer has no card-payment fees, so the full amount reaches the association (your bank may apply its own charges).",
 holder="Account holder", iban="IBAN", cf="Tax code", reason="Reference", reason_v="Donazione liberale DonorScribe", copy="Copy IBAN", copied="IBAN copied",
 bank_note="Do not write personal data in the reference. If you would like a receipt, write to info@ilfuturoeditutti.it with the date and amount.",
 card_h="Or give by card", rec="Suggested donation", sup="Supporter",
 cards=[("39","Suggested donation","With €39 you help maintain and improve DonorScribe, give room to develop other free tools and fund the association’s projects. Thank you for helping us turn a useful tool into new opportunities for everyone."),
        ("50","Supporter","Thank you for giving continuity to our work: your gift supports our free tools and our initiatives for families."),
        ("80","Supporter","Thank you for helping us look ahead: your gift supports the development of new tools and projects for autonomy and inclusion."),
        ("100","Supporter","Thank you for believing in a shared future: your gift helps our projects continue, including “Dopo di Noi” (the future of people with disabilities when their families can no longer care for them).")],
 other="Other amount", other_t="Thank you for every gift, whatever the amount you choose.",
 sumup_off="Give with SumUp: being activated", sumup_note="Card payments go through SumUp. A donation is separate from the membership fee.",
 free="The key is yours anyway. The licence is free and identical for everyone. The suggested amount is not required: you may give a different amount, or not give at all.",
 sup_note="“Supporter” is a symbolic recognition: it gives no advantages, features or membership status.",
 imp_eyebrow="What donations are for", imp_h="Donations support the association’s mission.",
 imp_items=["ACCANTO: listening, guidance and support for families","Family support and psychological help","Autonomy, rights and Life Project","Dopo di Noi (life after the parents)","Research and innovation","Accessible technology, including DonorScribe"],
 imp_note="These are not restricted funds: every gift supports the association’s mission as a whole. We will publish results and reports only with documented data, updated every quarter.",
 fiscal="Tax benefits and receipt", fiscal_link="Information on the Support us page (in Italian)",
 do_eyebrow="Support", do_title="Donate | Il Futuro è di Tutti APS-ETS", do_desc="Donate by bank transfer or card: support the projects of Il Futuro è di Tutti APS-ETS and free digital tools such as DonorScribe.",
 do_h1="Let’s care for others, together.", do_lead="With your gift we turn solidarity into concrete answers: families accompanied, autonomy, inclusion and free digital tools.",
 more="Discover DonorScribe", member_note="The membership fee is not a donation: see the Support us page (in Italian).",
 f_assoc="Social Promotion Association – Third Sector Entity (Italy)", f_seat="Registered office: Pinarolo Po (PV), Italy", f_cf="Tax code", draft="Unpublished draft"),
"fr": dict(
 skip="Aller au contenu", lang_label="Langue", nav_ds="DonorScribe", nav_donate="Faire un don", nav_support="Soutenez-nous",
 ds_title="DonorScribe | Il Futuro è di Tutti APS-ETS",
 ds_desc="DonorScribe : l’outil gratuit de l’association pour transcrire et traduire de l’audio et de la vidéo. Demandez votre licence gratuite.",
 ds_eyebrow="Outils numériques gratuits", ds_h1="DonorScribe : un outil gratuit, pensé pour être utile.",
 ds_lead="Il Futuro è di Tutti APS-ETS met DonorScribe à disposition pour transcrire et traduire des enregistrements audio et vidéo, simplement et de façon accessible. La licence est gratuite.",
 cta_lic="Demander la licence gratuite", cta_don="Soutenir nos projets",
 what_h="Qu’est-ce que DonorScribe", what_p1="DonorScribe est un programme pour ordinateur qui aide à transformer des enregistrements audio et vidéo en texte et à le traduire. Il est né des besoins de l’association et est offert gratuitement à toute personne qui peut le trouver utile : études, recherche, travail, bénévolat, accessibilité.",
 what_p2="Il fonctionne sur votre ordinateur. Nous ne téléversons pas vos contenus sur nos serveurs.",
 lic_h="La licence est gratuite", lic_li=["Chaque licence permet d’utiliser DonorScribe sur un ordinateur à la fois et peut être transférée gratuitement vers un autre ordinateur.","La licence est identique pour tous, que vous choisissiez de faire un don ou non.","La licence est réservée aux personnes majeures : les parents peuvent la demander pour leurs enfants."],
 lic_how="Comment l’obtenir", lic_how_p="Remplissez le formulaire de demande et confirmez votre contact (e-mail ou Telegram). Vous recevrez la clé d’activation sous 7 jours.",
 lic_form="Formulaire de demande : bientôt disponible", lic_mail="Écrivez-nous pour la licence", lic_mail_subj="Demande de licence gratuite DonorScribe",
 lic_mail_note="Si vous n’avez ni e-mail ni Telegram, écrivez-nous, y compris par l’intermédiaire d’une personne de confiance :",
 pay_eyebrow="Don libre", pay_h="Un don, un avenir partagé.", pay_intro="Choisissez librement comment soutenir nos projets. Le don est toujours volontaire et n’est pas le prix de la licence.",
 bank_eyebrow="Virement, sans frais SumUp", bank_h="Donnez directement depuis votre compte.", bank_p="Le virement n’entraîne pas les frais du paiement par carte : la somme arrive entière à l’association (votre banque peut appliquer ses propres frais).",
 holder="Titulaire", iban="IBAN", cf="Code fiscal", reason="Libellé", reason_v="Donazione liberale DonorScribe", copy="Copier l’IBAN", copied="IBAN copié",
 bank_note="N’écrivez pas de données personnelles dans le libellé. Pour un reçu, écrivez à info@ilfuturoeditutti.it en indiquant la date et le montant.",
 card_h="Ou donnez par carte", rec="Don conseillé", sup="Soutien",
 cards=[("39","Don conseillé","Avec 39 € vous contribuez à maintenir et améliorer DonorScribe, à donner de l’élan à d’autres outils gratuits et à financer les projets de l’association. Merci de nous aider à transformer un outil utile en nouvelles opportunités pour tous."),
        ("50","Don de soutien","Merci de donner de la continuité à notre travail : votre contribution soutient les outils gratuits et les initiatives pour les familles."),
        ("80","Don de soutien","Merci de nous aider à regarder devant : votre contribution soutient le développement de nouveaux outils et les projets pour l’autonomie et l’inclusion."),
        ("100","Don de soutien","Merci de croire en un avenir partagé : votre contribution aide nos projets à durer, y compris « Dopo di Noi » (l’avenir des personnes handicapées lorsque leurs proches ne pourront plus s’en occuper).")],
 other="Autre montant", other_t="Merci pour chaque contribution, quelle que soit la somme choisie.",
 sumup_off="Donner avec SumUp : en cours d’activation", sumup_note="Le paiement par carte passe par SumUp. Le don est distinct de la cotisation.",
 free="La clé est à vous de toute façon. La licence est gratuite et identique pour tous. Le montant conseillé n’est pas exigé : vous pouvez donner une autre somme, ou ne rien donner.",
 sup_note="« Soutien » est une reconnaissance symbolique : elle ne donne ni avantage, ni fonction, ni qualité de membre.",
 imp_eyebrow="À quoi servent les dons", imp_h="Les dons soutiennent les finalités de l’association.",
 imp_items=["ACCANTO : écoute, orientation et accompagnement des familles","Soutien aux familles et aide psychologique","Autonomie, droits et Projet de vie","Dopo di Noi (l’après-parents)","Recherche et innovation","Technologie accessible, y compris DonorScribe"],
 imp_note="Ce ne sont pas des fonds affectés : chaque contribution soutient l’ensemble des finalités de l’association. Nous ne publierons des résultats et des comptes qu’à partir de données documentées, mises à jour chaque trimestre.",
 fiscal="Avantages fiscaux et reçu", fiscal_link="Informations sur la page « Soutenez-nous » (en italien)",
 do_eyebrow="Soutenir", do_title="Faire un don | Il Futuro è di Tutti APS-ETS", do_desc="Donnez par virement ou par carte : soutenez les projets de Il Futuro è di Tutti APS-ETS et des outils numériques gratuits comme DonorScribe.",
 do_h1="Ensemble, prenons soin des autres.", do_lead="Avec votre don, nous transformons la solidarité en réponses concrètes : familles accompagnées, autonomie, inclusion et outils numériques gratuits.",
 more="Découvrir DonorScribe", member_note="La cotisation n’est pas un don : voir la page « Soutenez-nous » (en italien).",
 f_assoc="Association de promotion sociale – Entité du Troisième secteur (Italie)", f_seat="Siège : Pinarolo Po (PV), Italie", f_cf="Code fiscal", draft="Brouillon non publié"),
"de": dict(
 skip="Zum Inhalt springen", lang_label="Sprache", nav_ds="DonorScribe", nav_donate="Spenden", nav_support="Unterstützen",
 ds_title="DonorScribe | Il Futuro è di Tutti APS-ETS",
 ds_desc="DonorScribe: das kostenlose Werkzeug des Vereins zum Transkribieren und Übersetzen von Audio und Video. Fordern Sie Ihre kostenlose Lizenz an.",
 ds_eyebrow="Kostenlose digitale Werkzeuge", ds_h1="DonorScribe: ein kostenloses Werkzeug, das nützlich sein soll.",
 ds_lead="Il Futuro è di Tutti APS-ETS stellt DonorScribe bereit, um Audio- und Videoaufnahmen einfach und barrierearm zu transkribieren und zu übersetzen. Die Lizenz ist kostenlos.",
 cta_lic="Kostenlose Lizenz anfordern", cta_don="Unsere Projekte unterstützen",
 what_h="Was ist DonorScribe", what_p1="DonorScribe ist ein Computerprogramm, das hilft, Audio- und Videoaufnahmen in Text umzuwandeln und zu übersetzen. Es ist aus den Bedürfnissen des Vereins entstanden und wird allen kostenlos angeboten, die es nützlich finden: Studium, Forschung, Beruf, Ehrenamt, Barrierefreiheit.",
 what_p2="Es läuft auf Ihrem Computer. Wir laden Ihre Inhalte nicht auf unsere Server hoch.",
 lic_h="Die Lizenz ist kostenlos", lic_li=["Jede Lizenz erlaubt die Nutzung von DonorScribe auf jeweils einem Computer und kann kostenlos auf einen anderen Computer übertragen werden.","Die Lizenz ist für alle gleich, unabhängig davon, ob Sie spenden oder nicht.","Die Lizenz ist Volljährigen vorbehalten: Eltern können sie für ihre Kinder anfordern."],
 lic_how="So erhalten Sie sie", lic_how_p="Füllen Sie das Anfrageformular aus und bestätigen Sie Ihren Kontakt (E-Mail oder Telegram). Den Aktivierungsschlüssel erhalten Sie innerhalb von 7 Tagen.",
 lic_form="Anfrageformular: demnächst verfügbar", lic_mail="Schreiben Sie uns zur Lizenz", lic_mail_subj="Anfrage kostenlose DonorScribe-Lizenz",
 lic_mail_note="Wenn Sie weder E-Mail noch Telegram haben, schreiben Sie uns, auch über eine Vertrauensperson:",
 pay_eyebrow="Freiwillige Spende", pay_h="Eine Gabe, eine gemeinsame Zukunft.", pay_intro="Entscheiden Sie frei, wie Sie unsere Projekte unterstützen. Eine Spende ist immer freiwillig und nicht der Preis der Lizenz.",
 bank_eyebrow="Überweisung, ohne SumUp-Gebühren", bank_h="Spenden Sie direkt von Ihrem Konto.", bank_p="Bei einer Überweisung fallen keine Kartenzahlungsgebühren an, der volle Betrag kommt beim Verein an (Ihre Bank kann eigene Kosten berechnen).",
 holder="Kontoinhaber", iban="IBAN", cf="Steuernummer", reason="Verwendungszweck", reason_v="Donazione liberale DonorScribe", copy="IBAN kopieren", copied="IBAN kopiert",
 bank_note="Schreiben Sie keine personenbezogenen Daten in den Verwendungszweck. Für eine Quittung schreiben Sie an info@ilfuturoeditutti.it mit Datum und Betrag.",
 card_h="Oder spenden Sie per Karte", rec="Empfohlene Spende", sup="Unterstützende Spende",
 cards=[("39","Empfohlene Spende","Mit 39 € helfen Sie, DonorScribe zu erhalten und zu verbessern, Raum für weitere kostenlose Werkzeuge zu schaffen und die Projekte des Vereins zu finanzieren. Danke, dass Sie uns helfen, ein nützliches Werkzeug in neue Chancen für alle zu verwandeln."),
        ("50","Unterstützende Spende","Danke, dass Sie unserer Arbeit Kontinuität geben: Ihr Beitrag unterstützt die kostenlosen Werkzeuge und die Initiativen für Familien."),
        ("80","Unterstützende Spende","Danke, dass Sie uns helfen, nach vorn zu schauen: Ihr Beitrag unterstützt die Entwicklung neuer Werkzeuge und Projekte für Selbstständigkeit und Inklusion."),
        ("100","Unterstützende Spende","Danke, dass Sie an eine gemeinsame Zukunft glauben: Ihr Beitrag hilft, unsere Projekte fortzuführen, auch „Dopo di Noi“ (die Zukunft von Menschen mit Behinderung, wenn ihre Angehörigen sich nicht mehr kümmern können).")],
 other="Anderer Betrag", other_t="Danke für jeden Beitrag, in welcher Höhe auch immer.",
 sumup_off="Mit SumUp spenden: wird aktiviert", sumup_note="Kartenzahlungen laufen über SumUp. Eine Spende ist vom Mitgliedsbeitrag getrennt.",
 free="Der Schlüssel gehört Ihnen in jedem Fall. Die Lizenz ist kostenlos und für alle gleich. Der empfohlene Betrag wird nicht verlangt: Sie können einen anderen Betrag spenden oder gar nicht spenden.",
 sup_note="„Unterstützende Spende“ ist eine symbolische Anerkennung: Sie bietet keine Vorteile, Funktionen oder Mitgliedschaft.",
 imp_eyebrow="Wofür Spenden da sind", imp_h="Spenden unterstützen die Ziele des Vereins.",
 imp_items=["ACCANTO: Zuhören, Orientierung und Begleitung von Familien","Familienunterstützung und psychologische Hilfe","Selbstständigkeit, Rechte und Lebensprojekt","Dopo di Noi (das Leben nach den Eltern)","Forschung und Innovation","Barrierefreie Technologie, einschließlich DonorScribe"],
 imp_note="Es handelt sich nicht um zweckgebundene Mittel: Jeder Beitrag unterstützt die Ziele des Vereins insgesamt. Ergebnisse und Rechenschaft veröffentlichen wir nur mit belegten Daten, vierteljährlich aktualisiert.",
 fiscal="Steuervorteile und Quittung", fiscal_link="Informationen auf der Seite „Unterstützen“ (auf Italienisch)",
 do_eyebrow="Unterstützen", do_title="Spenden | Il Futuro è di Tutti APS-ETS", do_desc="Spenden Sie per Überweisung oder Karte: unterstützen Sie die Projekte von Il Futuro è di Tutti APS-ETS und kostenlose digitale Werkzeuge wie DonorScribe.",
 do_h1="Gemeinsam füreinander sorgen.", do_lead="Mit Ihrer Spende verwandeln wir Solidarität in konkrete Antworten: begleitete Familien, Selbstständigkeit, Inklusion und kostenlose digitale Werkzeuge.",
 more="DonorScribe entdecken", member_note="Der Mitgliedsbeitrag ist keine Spende: siehe Seite „Unterstützen“ (auf Italienisch).",
 f_assoc="Verein zur Förderung des Gemeinwesens – Einrichtung des Dritten Sektors (Italien)", f_seat="Sitz: Pinarolo Po (PV), Italien", f_cf="Steuernummer", draft="Unveröffentlichter Entwurf"),
"es": dict(
 skip="Ir al contenido", lang_label="Idioma", nav_ds="DonorScribe", nav_donate="Donar", nav_support="Apóyanos",
 ds_title="DonorScribe | Il Futuro è di Tutti APS-ETS",
 ds_desc="DonorScribe: la herramienta gratuita de la asociación para transcribir y traducir audio y vídeo. Solicita tu licencia gratuita.",
 ds_eyebrow="Herramientas digitales gratuitas", ds_h1="DonorScribe: una herramienta gratuita, pensada para ser útil.",
 ds_lead="Il Futuro è di Tutti APS-ETS pone a tu disposición DonorScribe para transcribir y traducir grabaciones de audio y vídeo de forma sencilla y accesible. La licencia es gratuita.",
 cta_lic="Solicitar la licencia gratuita", cta_don="Apoya nuestros proyectos",
 what_h="Qué es DonorScribe", what_p1="DonorScribe es un programa para ordenador que ayuda a convertir grabaciones de audio y vídeo en texto y a traducirlo. Nació de las necesidades de la asociación y se ofrece gratis a quien pueda encontrarlo útil: estudio, investigación, trabajo, voluntariado, accesibilidad.",
 what_p2="Funciona en tu ordenador. No subimos tus contenidos a nuestros servidores.",
 lic_h="La licencia es gratuita", lic_li=["Cada licencia permite usar DonorScribe en un ordenador a la vez y puede transferirse gratis a otro ordenador.","La licencia es idéntica para todos, decidas donar o no.","La licencia es solo para personas mayores de edad: los padres pueden solicitarla para sus hijos."],
 lic_how="Cómo obtenerla", lic_how_p="Rellena el formulario de solicitud y confirma tu contacto (correo electrónico o Telegram). Recibirás la clave de activación en un plazo de 7 días.",
 lic_form="Formulario de solicitud: próximamente", lic_mail="Escríbenos sobre la licencia", lic_mail_subj="Solicitud de licencia gratuita de DonorScribe",
 lic_mail_note="Si no tienes correo electrónico ni Telegram, escríbenos, también a través de una persona de confianza:",
 pay_eyebrow="Donación libre", pay_h="Un regalo, un futuro compartido.", pay_intro="Elige libremente cómo apoyar nuestros proyectos. La donación es siempre voluntaria y no es el precio de la licencia.",
 bank_eyebrow="Transferencia, sin comisiones de SumUp", bank_h="Dona directamente desde tu cuenta.", bank_p="La transferencia no tiene las comisiones del pago con tarjeta, así que llega completa a la asociación (tu banco puede aplicar sus propios costes).",
 holder="Titular", iban="IBAN", cf="Código fiscal", reason="Concepto", reason_v="Donazione liberale DonorScribe", copy="Copiar IBAN", copied="IBAN copiado",
 bank_note="No escribas datos personales en el concepto. Si quieres un recibo, escribe a info@ilfuturoeditutti.it indicando la fecha y el importe.",
 card_h="O dona con tarjeta", rec="Donación recomendada", sup="Apoyo",
 cards=[("39","Donación recomendada","Con 39 € contribuyes a mantener y mejorar DonorScribe, a dar impulso a otras herramientas gratuitas y a financiar los proyectos de la asociación. Gracias por ayudarnos a convertir una herramienta útil en nuevas oportunidades para todos."),
        ("50","Donación de apoyo","Gracias por dar continuidad a nuestro trabajo: tu aportación sostiene las herramientas gratuitas y las iniciativas para las familias."),
        ("80","Donación de apoyo","Gracias por ayudarnos a mirar hacia delante: tu aportación sostiene el desarrollo de nuevas herramientas y los proyectos de autonomía e inclusión."),
        ("100","Donación de apoyo","Gracias por creer en un futuro compartido: tu aportación ayuda a dar continuidad a nuestros proyectos, también al «Dopo di Noi» (el futuro de las personas con discapacidad cuando sus familiares ya no puedan cuidarlas).")],
 other="Otro importe", other_t="Gracias por cada aportación, sea cual sea la cantidad que elijas.",
 sumup_off="Donar con SumUp: en activación", sumup_note="El pago con tarjeta pasa por SumUp. La donación es distinta de la cuota de socio.",
 free="La clave es tuya de todos modos. La licencia es gratuita e idéntica para todos. El importe recomendado no es obligatorio: puedes donar otra cantidad o no donar.",
 sup_note="«Apoyo» es un reconocimiento simbólico: no da ventajas, funciones ni condición de socio.",
 imp_eyebrow="Para qué sirven las donaciones", imp_h="Las donaciones sostienen los fines de la asociación.",
 imp_items=["ACCANTO: escucha, orientación y acompañamiento de las familias","Apoyo a las familias y ayuda psicológica","Autonomía, derechos y Proyecto de Vida","Dopo di Noi (el futuro tras los padres)","Investigación e innovación","Tecnología accesible, incluido DonorScribe"],
 imp_note="No son fondos finalistas: cada aportación sostiene los fines de la asociación en su conjunto. Solo publicaremos resultados y rendición de cuentas con datos documentados, actualizados cada trimestre.",
 fiscal="Ventajas fiscales y recibo", fiscal_link="Información en la página «Apóyanos» (en italiano)",
 do_eyebrow="Apoya", do_title="Donar | Il Futuro è di Tutti APS-ETS", do_desc="Dona por transferencia o con tarjeta: apoya los proyectos de Il Futuro è di Tutti APS-ETS y herramientas digitales gratuitas como DonorScribe.",
 do_h1="Cuidemos juntos de los demás.", do_lead="Con tu aportación convertimos la solidaridad en respuestas concretas: familias acompañadas, autonomía, inclusión y herramientas digitales gratuitas.",
 more="Descubre DonorScribe", member_note="La cuota de socio no es una donación: consulta la página «Apóyanos» (en italiano).",
 f_assoc="Asociación de Promoción Social – Ente del Tercer Sector (Italia)", f_seat="Sede: Pinarolo Po (PV), Italia", f_cf="Código fiscal", draft="Borrador no publicado"),
}

# ---- Testi v6 di ChatGPT (11/12/2026), file TESTI_SITO_v6_EN.md / _FR.md: sovrascrivono le traduzioni redazionali.
# Omesso di proposito: la consegna anticipata della chiave per chi dona (dubbio giuridico-fiscale, non pubblicare).
T["en"].update(dict(
 ds_desc="DonorScribe: a free tool from Il Futuro è di Tutti APS-ETS to turn audio and video into text you can read, review and use. Request your free licence.",
 ds_eyebrow="A free tool from our association", ds_h1="DonorScribe",
 ds_lead="Turn audio and video into text you can read, review and use in your everyday activities. For studying, working, conducting research and organising information. DonorScribe is a free tool provided by Il Futuro è di Tutti APS-ETS.",
 lic_free_line="Your licence is free, even if you choose not to donate.",
 what_h="What you can do with DonorScribe", what_p1="",
 what_items=[("Transcribe","Turn audio and video recordings into text you can review and edit."),("Dictate and organise","Work with your written content using the features available in your installed version."),("Translate and subtitle","Make content more accessible and overcome language barriers.")],
 who_h="Who is it for?", who_p="Students, teachers, researchers, professionals, associations and anyone working with audio, video and text. Always check automatically generated results before using them to make important decisions.",
 content_h="Your content", content_p="Local processing takes place on your computer. Features using external services are activated only if you choose to use them, after receiving relevant information.",
 lic_h="Request your free licence",
 lic_li=["Complete the form.","Verify your contact details.","Receive your activation key.","Install and activate DonorScribe."],
 lic_ol=True,
 lic_how="The key is yours either way.",
 lic_how_p="One active installation per licence, transferable to another computer free of charge. Receive your licence by email or, if you do not have an email address, via Telegram. You must be at least 18 years old to request a licence. If you are under 18, ask a parent or legal guardian to request it in their own name. If you choose not to donate, you will receive your key within 7 calendar days of completing your request and verifying your contact details. Delivery is scheduled for the seventh day, by email or Telegram. The key is the same and all features are identical. No donation is required.",
 lic_form="Request your free licence: form coming soon",
 pay_h="A gift, a shared future.", pay_intro="Choose the contribution that feels right for you.", pay_eyebrow="Voluntary donation",
 bank_eyebrow="No SumUp processing fees", bank_h="Bank transfer",
 bank_p="Your donation goes directly into the association’s bank account without SumUp processing fees. Your bank or intermediary banks may apply their own charges, particularly for international transfers or currency conversions. If no banking or intermediary charges are deducted, the full amount reaches our association.",
 reason="Payment reference", reason_v="DonorScribe voluntary donation",
 bank_note="Do not include your name, email address, telephone number or other personal information in the payment reference. Bank transfers are verified against our bank statement. We will thank you once your donation has been verified, provided we have associated contact details.",
 card_h="Card via SumUp",
 cards=[("39","Suggested donation","Turn a useful tool into an act of solidarity. Help support our projects, maintain and improve DonorScribe and develop other free tools."),
        ("50","Supporter","Being there for others. Thank you for helping us build a network of listening, guidance and support for families."),
        ("80","Supporter","Making a lasting difference. Thank you for helping us sustain our projects and promote new opportunities for independence and inclusion."),
        ("100","Supporter","Building the future. Thank you for strengthening our commitment to families, life beyond family care and innovation.")],
 other_t="Choose any amount you wish to give. Thank you for every contribution, whatever the amount.",
 sumup_off="Donate with SumUp: coming soon", sumup_note="Card payments go through SumUp. A donation is separate from the membership fee.",
 free="The key is yours either way. The suggested amount is not compulsory. You may give a different amount or choose not to donate. The key is the same and all features are identical. No donation is required.",
 sup_note="Suggested amounts do not correspond to the purchase of specific services or features. The Supporter designation is symbolic and does not confer membership, privileges or additional services.",
 imp_eyebrow="What your donations make possible", imp_h="Donations support our association’s aims.",
 imp_items=["ACCANTO: listening, guidance and ongoing support.","Family support: psychological support, sharing experiences and mutual assistance.","Independence and rights: access to opportunities and personalised life planning.","Dopo di Noi: building independent futures and supported housing solutions.","Research and innovation: promoting new therapeutic and assistive opportunities.","Accessible technology: DonorScribe and other free digital tools."],
 imp_note="Donations support our association’s aims, including the reasonable costs of maintaining and improving DonorScribe and developing other free tools. We are committed to reporting the resources received, expenditure and results achieved, distinguishing software costs from other activities. Donations received, processing fees and fundraising costs will be reported separately. We will update this section regularly.",
 first_h="The first steps we have taken",
 first_items=["Building a community of families: our association grew out of families’ lived experiences and a desire to turn individual challenges into shared solutions.","Making rights more accessible: we have started preparing information and resources to help families navigate procedures for individual, personalised and participatory life planning (Progetto di Vita).","An accessible point of reference for families: we have created our association’s website, presenting our aims, the ACCANTO project and ways to contact us."],
 do_h1="Let’s care for others, together.", do_lead="Together, we can make a real difference. At Il Futuro è di Tutti APS-ETS we want to turn solidarity into practical support: helping families, providing guidance and psychological support, promoting independence and inclusion, and building new opportunities for life beyond family care (Dopo di Noi). Your donation also helps us maintain and improve DonorScribe and develop other free, accessible and useful digital tools. We want to build projects not just for people, but together with them.",
))
T["fr"].update(dict(
 ds_desc="DonorScribe : un outil gratuit proposé par Il Futuro è di Tutti APS-ETS pour transformer l’audio et la vidéo en textes. Demandez votre licence gratuite.",
 ds_eyebrow="Un outil gratuit proposé par notre association", ds_h1="DonorScribe",
 ds_lead="Transformez vos fichiers audio et vidéo en textes à lire, à vérifier et à utiliser dans vos activités quotidiennes. Pour étudier, travailler, mener des recherches et organiser vos informations. DonorScribe est un outil mis gratuitement à votre disposition par Il Futuro è di Tutti APS-ETS.",
 lic_free_line="Votre licence est gratuite, même si vous choisissez de ne pas faire de don.",
 what_h="Que pouvez-vous faire avec DonorScribe ?", what_p1="",
 what_items=[("Transcrire","Transformez vos enregistrements audio et vidéo en textes que vous pouvez vérifier et retravailler."),("Dicter et organiser","Travaillez sur vos contenus textuels grâce aux fonctionnalités disponibles dans votre version du logiciel."),("Traduire et sous-titrer","Rendez les contenus plus accessibles et dépassez les barrières linguistiques.")],
 who_h="À qui s’adresse DonorScribe ?", who_p="Aux étudiants, enseignants, chercheurs, professionnels, associations et à toute personne travaillant avec des contenus audio, vidéo et textuels. Vérifiez toujours les résultats générés automatiquement avant de les utiliser pour prendre des décisions importantes.",
 content_h="Vos contenus", content_p="Les traitements locaux sont effectués sur votre ordinateur. Les fonctionnalités utilisant des services externes ne sont activées qu’à votre initiative, après vous en avoir informé.",
 lic_h="Demandez votre licence gratuite",
 lic_li=["Remplissez le formulaire.","Confirmez vos coordonnées.","Recevez votre clé d’activation.","Installez et activez DonorScribe."],
 lic_ol=True,
 lic_how="Vous recevrez votre clé, avec ou sans don.",
 lic_how_p="Une seule installation active par licence, transférable gratuitement vers un autre ordinateur. Vous pouvez recevoir votre licence par e-mail ou, si vous ne disposez pas d’une adresse e-mail, via Telegram. Vous devez avoir au moins 18 ans pour demander une licence. Si vous êtes mineur, demandez à un parent ou à votre représentant légal de la demander en son propre nom. Si vous ne faites pas de don, vous recevrez votre clé dans un délai de 7 jours calendaires à compter de votre demande complète, après vérification de vos coordonnées. L’envoi est programmé au septième jour, par e-mail ou Telegram. La clé est la même et les fonctionnalités sont identiques. Aucun don n’est obligatoire.",
 lic_form="Demandez votre licence gratuite : formulaire bientôt disponible",
 pay_h="Un don, un avenir partagé.", pay_intro="Choisissez librement votre contribution.", pay_eyebrow="Don libre",
 bank_eyebrow="Sans frais de traitement SumUp", bank_h="Virement bancaire",
 bank_p="Votre don est versé directement sur le compte bancaire de l’association, sans frais de traitement SumUp. Votre banque ou d’éventuelles banques intermédiaires peuvent appliquer leurs propres frais, notamment pour les virements internationaux ou les conversions de devises. Si aucun frais bancaire ou d’intermédiation n’est déduit, l’intégralité du montant revient à notre association.",
 reason="Motif du virement", reason_v="Don volontaire DonorScribe",
 bank_note="N’indiquez ni votre nom, ni votre adresse e-mail, ni votre numéro de téléphone, ni aucune autre donnée personnelle dans le motif du virement. Les virements sont vérifiés sur notre relevé bancaire. Nous vous adresserons un remerciement après vérification, si nous disposons de coordonnées associées à votre don.",
 card_h="Carte bancaire via SumUp",
 cards=[("39","Don conseillé","Transformez un outil utile en un geste de solidarité. Contribuez aux projets de l’association, à la maintenance et à l’amélioration de DonorScribe ainsi qu’au développement d’autres outils gratuits."),
        ("50","Soutien","Être aux côtés des autres. Merci de nous aider à construire un réseau d’écoute, d’orientation et de soutien pour les familles."),
        ("80","Soutien","Agir dans la durée. Merci de contribuer à la continuité de nos projets et à de nouvelles possibilités d’autonomie et d’inclusion."),
        ("100","Soutien","Construire l’avenir. Merci de renforcer notre engagement auprès des familles, pour le Dopo di Noi et pour l’innovation.")],
 other_t="Choisissez librement le montant de votre contribution. Merci pour chaque don, quel qu’en soit le montant.",
 sumup_off="Faire un don avec SumUp : bientôt disponible", sumup_note="Le paiement par carte passe par SumUp. Le don est distinct de la cotisation.",
 free="Vous recevrez votre clé, avec ou sans don. Le montant conseillé n’est pas obligatoire. Vous pouvez choisir un autre montant ou ne pas faire de don. La clé est la même et les fonctionnalités sont identiques. Aucun don n’est obligatoire.",
 sup_note="Les montants proposés sont indicatifs et ne correspondent pas à l’achat de prestations ou de fonctionnalités spécifiques. La mention « Soutien » est symbolique et ne confère ni la qualité de membre de l’association, ni privilège, ni service supplémentaire.",
 imp_eyebrow="Ce que vos dons rendent possible", imp_h="Les dons soutiennent les missions de notre association.",
 imp_items=["ACCANTO : écoute, orientation et accompagnement.","Soutien aux familles : soutien psychologique, partage d’expériences et entraide.","Autonomie et droits : accès aux dispositifs et projets de vie personnalisés.","Dopo di Noi : perspectives d’autonomie et solutions de logement accompagné.","Recherche et innovation : nouvelles possibilités thérapeutiques et d’assistance.","Technologie accessible : DonorScribe et autres outils numériques gratuits."],
 imp_note="Les dons soutiennent les missions de l’association, y compris les coûts raisonnables de maintenance et d’amélioration de DonorScribe et le développement d’autres outils gratuits. Nous nous engageons à rendre compte des ressources reçues, des dépenses engagées et des résultats obtenus, en distinguant les coûts du logiciel des autres activités associatives. Les dons reçus, les éventuels frais de traitement et les coûts de collecte seront présentés séparément. Nous actualiserons régulièrement cette rubrique.",
 first_h="Nos premiers pas",
 first_items=["Construire une communauté de familles : notre association est née de l’expérience des familles et de la volonté de transformer des difficultés individuelles en réponses collectives.","Rendre les droits plus accessibles : nous avons commencé à préparer des ressources pour aider les familles à s’orienter dans les démarches relatives au projet de vie individuel, personnalisé et participatif (Progetto di Vita).","Un point de référence accessible aux familles : nous avons créé le site de notre association, qui présente nos missions, le projet ACCANTO et les moyens de nous contacter."],
 do_lead="Ensemble, nous pouvons faire une réelle différence. Avec Il Futuro è di Tutti APS-ETS, nous souhaitons transformer la solidarité en réponses concrètes : soutenir les familles, proposer un accompagnement et un soutien psychologique, promouvoir l’autonomie et l’inclusion, et construire de nouvelles perspectives pour la vie au-delà de l’accompagnement familial (Dopo di Noi). Votre don nous permet également de maintenir et d’améliorer DonorScribe et de développer d’autres outils numériques gratuits, accessibles et utiles. Nous souhaitons construire des projets non seulement pour les personnes, mais aussi avec elles.",
))

# ---- v6 ChatGPT: IT, DE, ES (stessa struttura di EN/FR). Come sopra: omessa la consegna anticipata per chi dona.
T["it"].update(dict(
 ds_desc="DonorScribe: uno strumento gratuito di Il Futuro è di Tutti APS-ETS per trasformare audio e video in testi. Richiedi la licenza gratuita.",
 ds_eyebrow="Uno strumento gratuito dell’associazione", ds_h1="DonorScribe",
 ds_lead="Trasforma audio e video in testi da leggere, rivedere e utilizzare nelle tue attività quotidiane. Per studiare, lavorare, fare ricerca e organizzare le tue informazioni. DonorScribe è uno strumento che Il Futuro è di Tutti APS-ETS mette gratuitamente a tua disposizione.",
 lic_free_line="La licenza è gratuita, anche se scegli di non donare.",
 what_h="Cosa puoi fare con DonorScribe", what_p1="",
 what_items=[("Trascrivere","Trasforma registrazioni audio e video in testi da verificare e rielaborare."),("Dettare e organizzare","Lavora con i tuoi contenuti testuali secondo le funzioni disponibili nella versione installata."),("Tradurre e sottotitolare","Rendi i contenuti più accessibili e supera le barriere linguistiche.")],
 who_h="A chi si rivolge", who_p="Studenti, docenti, ricercatori, professionisti, associazioni e chiunque desideri lavorare con audio, video e testi. Verifica sempre i risultati automatici prima di utilizzarli per decisioni importanti.",
 content_h="I tuoi contenuti", content_p="Le elaborazioni locali rimangono sul tuo computer. Le funzioni che utilizzano servizi esterni si attivano soltanto su tua scelta, previa informazione.",
 lic_h="Richiedi la tua licenza gratuita",
 lic_li=["Compila il modulo.","Conferma il recapito.","Ricevi la chiave di attivazione.","Installa e attiva DonorScribe."], lic_ol=True,
 lic_how="La chiave è tua comunque.",
 lic_how_p="Una sola installazione attiva per licenza, trasferibile gratuitamente a un altro computer. Puoi ricevere la licenza via e-mail oppure, se non disponi di un indirizzo e-mail, tramite Telegram. Per richiedere la licenza devi avere almeno 18 anni. Se sei minorenne, chiedi a un genitore o a chi esercita la responsabilità genitoriale di richiederla a proprio nome. Se non doni, la chiave ti arriverà entro 7 giorni di calendario dalla richiesta completa (con recapito verificato), con invio programmato al settimo giorno, via e-mail o Telegram. La chiave è la stessa e le funzioni sono identiche. Non è richiesta alcuna donazione.",
 lic_form="Richiedi la licenza gratuita: modulo in arrivo",
 pay_h="Un dono, un futuro condiviso.", pay_intro="Scegli liberamente il tuo contributo.", pay_eyebrow="Donazione liberale",
 bank_eyebrow="Senza commissioni SumUp", bank_h="Bonifico bancario",
 bank_p="Con il bonifico bancario la tua donazione arriva direttamente sul conto dell’associazione, senza le commissioni di elaborazione di SumUp. La tua banca o eventuali intermediari potrebbero applicare costi propri, soprattutto per trasferimenti internazionali o conversioni di valuta. Se non vengono trattenute spese bancarie o di intermediazione, l’intero importo arriva all’associazione.",
 reason="Causale", reason_v="Donazione liberale DonorScribe",
 bank_note="Non inserire nome, e-mail, telefono o altri dati personali nella causale. Il bonifico viene verificato sull’estratto conto. Riceverai un ringraziamento dopo la verifica, se disponiamo di un recapito associato alla donazione.",
 card_h="Carta tramite SumUp",
 cards=[("39","Donazione consigliata","Trasforma uno strumento utile in solidarietà. Contribuisci ai progetti dell’associazione, al mantenimento e miglioramento di DonorScribe e allo sviluppo di altri strumenti gratuiti."),
        ("50","Sostenitore","Essere accanto. Grazie per contribuire a costruire una rete di ascolto, orientamento e sostegno per le famiglie."),
        ("80","Sostenitore","Dare continuità. Grazie per aiutarci a dare continuità ai progetti e a promuovere nuove opportunità di autonomia e inclusione."),
        ("100","Sostenitore","Costruire il futuro. Grazie per dare maggiore forza al nostro impegno per le famiglie, il Dopo di Noi e l’innovazione.")],
 other_t="Scegli liberamente il contributo che desideri offrire. Grazie per ogni contributo, qualunque sia la somma che scegli.",
 sumup_off="Dona con SumUp: in arrivo", sumup_note="Il pagamento con carta passa da SumUp. La donazione è distinta dalla quota associativa.",
 free="La chiave è tua comunque. L’importo consigliato non è richiesto: puoi donare una somma diversa oppure non donare. La chiave è la stessa e le funzioni sono identiche. Non è richiesta alcuna donazione.",
 sup_note="Gli importi sono suggerimenti e non corrispondono all’acquisto di specifiche prestazioni o funzionalità. La denominazione Sostenitore è simbolica e non attribuisce la qualità di socio, privilegi o servizi aggiuntivi.",
 imp_eyebrow="Cosa rendono possibile le donazioni", imp_h="Le donazioni sostengono le finalità dell’associazione.",
 imp_items=["ACCANTO: ascolto, orientamento e accompagnamento.","Sostegno alle famiglie: supporto psicologico, condivisione e mutuo aiuto.","Autonomia e diritti: accesso alle opportunità e Progetto di Vita.","Dopo di Noi: costruire prospettive di vita e soluzioni abitative.","Ricerca e innovazione: promuovere nuove opportunità terapeutiche e assistive.","Tecnologia accessibile: DonorScribe e altri strumenti digitali gratuiti."],
 imp_note="Le donazioni sostengono le finalità dell’associazione, compresi i costi ragionevoli di mantenimento e miglioramento di DonorScribe e lo sviluppo di altri strumenti gratuiti. Vogliamo rendere conto delle risorse ricevute, delle spese sostenute e dei risultati raggiunti, distinguendo i costi del software dalle altre attività associative. Le risorse ricevute, le eventuali commissioni e i costi della raccolta saranno rendicontati separatamente. Aggiorneremo periodicamente questa sezione.",
 first_h="I primi passi che abbiamo compiuto",
 first_items=["Costruire una comunità di famiglie: l’associazione nasce dall’esperienza diretta delle famiglie e dalla volontà di trasformare difficoltà affrontate individualmente in risposte condivise.","Rendere i diritti più accessibili: abbiamo iniziato a predisporre materiali e strumenti informativi per aiutare le famiglie a orientarsi nelle procedure relative al Progetto di Vita individuale, personalizzato e partecipato.","Un riferimento accessibile per le famiglie: abbiamo realizzato il sito istituzionale dell’associazione, attraverso il quale presentiamo le nostre finalità, il progetto ACCANTO e le modalità per entrare in contatto con noi."],
 do_h1="Prenditi cura con noi.", do_lead="Insieme possiamo fare la differenza, concretamente. Con Il Futuro è di Tutti APS-ETS vogliamo trasformare la solidarietà in risposte concrete ai bisogni delle persone: sostenere le famiglie, offrire accompagnamento e supporto psicologico, promuovere l’autonomia e l’inclusione e costruire nuove prospettive per il Dopo di Noi. La tua donazione ci permette inoltre di mantenere e migliorare DonorScribe e di sviluppare altri strumenti digitali gratuiti, accessibili e utili. Non vogliamo soltanto realizzare progetti per le persone, ma costruirli insieme a loro.",
))
T["de"].update(dict(
 ds_desc="DonorScribe: ein kostenloses Werkzeug von Il Futuro è di Tutti APS-ETS, das Audio und Video in Texte umwandelt. Fordern Sie Ihre kostenlose Lizenz an.",
 ds_eyebrow="Ein kostenloses Werkzeug unseres Vereins", ds_h1="DonorScribe",
 ds_lead="Wandeln Sie Audio- und Videodateien in Texte um, die Sie lesen, überprüfen und für Ihre täglichen Aufgaben nutzen können. Zum Lernen, Arbeiten, Forschen und Organisieren Ihrer Informationen. DonorScribe wird Ihnen von Il Futuro è di Tutti APS-ETS kostenlos zur Verfügung gestellt.",
 lic_free_line="Ihre Lizenz ist kostenlos, auch wenn Sie sich gegen eine Spende entscheiden.",
 what_h="Was können Sie mit DonorScribe tun?", what_p1="",
 what_items=[("Transkribieren","Wandeln Sie Audio- und Videoaufnahmen in Texte um, die Sie überprüfen und bearbeiten können."),("Diktieren und organisieren","Bearbeiten Sie Ihre Texte mit den Funktionen Ihrer installierten Programmversion."),("Übersetzen und untertiteln","Machen Sie Inhalte leichter zugänglich und überwinden Sie Sprachbarrieren.")],
 who_h="Für wen ist DonorScribe gedacht?", who_p="Für Studierende, Lehrkräfte, Forschende, Berufstätige, Vereine und alle, die mit Audio, Video und Texten arbeiten. Überprüfen Sie automatisch erzeugte Ergebnisse, bevor Sie diese für wichtige Entscheidungen verwenden.",
 content_h="Ihre Inhalte", content_p="Die lokale Verarbeitung erfolgt auf Ihrem Computer. Funktionen, die externe Dienste nutzen, werden nur auf Ihren Wunsch und nach vorheriger Information aktiviert.",
 lic_h="Fordern Sie Ihre kostenlose Lizenz an",
 lic_li=["Füllen Sie das Formular aus.","Bestätigen Sie Ihre Kontaktdaten.","Erhalten Sie Ihren Aktivierungsschlüssel.","Installieren und aktivieren Sie DonorScribe."], lic_ol=True,
 lic_how="Ihren Lizenzschlüssel erhalten Sie in jedem Fall.",
 lic_how_p="Eine aktive Installation pro Lizenz, kostenlos auf einen anderen Computer übertragbar. Sie erhalten Ihre Lizenz per E-Mail oder, falls Sie keine E-Mail-Adresse besitzen, über Telegram. Für die Beantragung einer Lizenz müssen Sie mindestens 18 Jahre alt sein. Minderjährige können ihre Eltern oder gesetzlichen Vertreter bitten, die Lizenz im eigenen Namen zu beantragen. Wenn Sie nicht spenden, erhalten Sie Ihren Schlüssel innerhalb von 7 Kalendertagen nach vollständiger Antragstellung und Bestätigung Ihrer Kontaktdaten. Der Versand erfolgt planmäßig am siebten Tag per E-Mail oder Telegram. Der Lizenzschlüssel und sämtliche Funktionen sind identisch. Eine Spende ist nicht erforderlich.",
 lic_form="Kostenlose Lizenz anfordern: Formular folgt in Kürze",
 pay_h="Eine Spende, eine gemeinsame Zukunft.", pay_intro="Wählen Sie Ihren Beitrag frei.", pay_eyebrow="Freiwillige Spende",
 bank_eyebrow="Ohne SumUp-Zahlungsgebühren", bank_h="Banküberweisung",
 bank_p="Ihre Spende gelangt direkt auf das Vereinskonto, ohne dass SumUp-Zahlungsgebühren anfallen. Ihre Bank oder beteiligte Zwischenbanken können eigene Gebühren erheben, insbesondere bei internationalen Überweisungen oder Währungsumrechnungen. Sofern keine Bank- oder Vermittlungsgebühren abgezogen werden, kommt der gesamte Betrag unserem Verein zugute.",
 reason="Verwendungszweck", reason_v="Freiwillige Spende DonorScribe",
 bank_note="Geben Sie im Verwendungszweck weder Ihren Namen noch Ihre E-Mail-Adresse, Telefonnummer oder andere personenbezogene Daten an. Banküberweisungen werden anhand unseres Kontoauszugs überprüft. Nach Bestätigung Ihrer Spende erhalten Sie eine Dankesnachricht, sofern uns zugehörige Kontaktdaten vorliegen.",
 card_h="Kartenzahlung über SumUp",
 cards=[("39","Empfohlene Spende","Machen Sie aus einem nützlichen Werkzeug einen Beitrag zur Solidarität. Unterstützen Sie unsere Vereinsprojekte, die Wartung und Verbesserung von DonorScribe sowie die Entwicklung weiterer kostenloser Werkzeuge."),
        ("50","Unterstützung","Für andere da sein. Vielen Dank, dass Sie uns helfen, ein Netzwerk für Zuhören, Orientierung und Familienunterstützung aufzubauen."),
        ("80","Unterstützung","Nachhaltig etwas bewegen. Vielen Dank, dass Sie zur Fortführung unserer Projekte und zu neuen Möglichkeiten für Selbstständigkeit und Inklusion beitragen."),
        ("100","Unterstützung","Die Zukunft gestalten. Vielen Dank, dass Sie unser Engagement für Familien, das Dopo di Noi und Innovation stärken.")],
 other_t="Wählen Sie selbst, welchen Betrag Sie spenden möchten. Vielen Dank für jeden Beitrag, unabhängig von seiner Höhe.",
 sumup_off="Mit SumUp spenden: folgt in Kürze", sumup_note="Kartenzahlungen laufen über SumUp. Eine Spende ist vom Mitgliedsbeitrag getrennt.",
 free="Ihren Lizenzschlüssel erhalten Sie in jedem Fall. Der empfohlene Betrag ist nicht verpflichtend. Sie können einen anderen Betrag spenden oder auf eine Spende verzichten. Der Lizenzschlüssel und sämtliche Funktionen sind identisch. Eine Spende ist nicht erforderlich.",
 sup_note="Die vorgeschlagenen Beträge dienen der Orientierung und entsprechen nicht dem Kauf bestimmter Leistungen oder Funktionen. Die Bezeichnung „Unterstützung“ ist symbolisch und begründet weder eine Vereinsmitgliedschaft noch besondere Vorteile oder zusätzliche Leistungen.",
 imp_eyebrow="Was Ihre Spenden ermöglichen", imp_h="Ihre Spenden unterstützen unsere Vereinsziele.",
 imp_items=["ACCANTO: Zuhören, Orientierung und Begleitung.","Familienunterstützung: psychologische Unterstützung, Erfahrungsaustausch und gegenseitige Hilfe.","Selbstständigkeit und Rechte: Zugang zu Angeboten und individuelle Lebensplanung.","Dopo di Noi: selbstbestimmte Lebensperspektiven und betreute Wohnformen.","Forschung und Innovation: neue therapeutische und unterstützende Möglichkeiten.","Zugängliche Technologie: DonorScribe und weitere kostenlose digitale Werkzeuge."],
 imp_note="Spenden unterstützen die Vereinsziele, einschließlich der angemessenen Kosten für die Wartung und Verbesserung von DonorScribe und die Entwicklung weiterer kostenloser Werkzeuge. Wir möchten über erhaltene Mittel, entstandene Ausgaben und erzielte Ergebnisse berichten und dabei die Softwarekosten von anderen Vereinsaktivitäten unterscheiden. Erhaltene Spenden, etwaige Zahlungsgebühren und Kosten der Spendenbeschaffung werden gesondert ausgewiesen. Wir werden diesen Bereich regelmäßig aktualisieren.",
 first_h="Unsere ersten Schritte",
 first_items=["Eine Gemeinschaft von Familien aufbauen: Unser Verein entstand aus den persönlichen Erfahrungen von Familien und dem Wunsch, individuelle Herausforderungen in gemeinsame Lösungen zu verwandeln.","Rechte leichter zugänglich machen: Wir haben begonnen, Informationsmaterialien und Hilfsmittel zu erstellen, die Familien bei den Verfahren zur individuellen, personalisierten und partizipativen Lebensplanung (Progetto di Vita) unterstützen.","Eine zugängliche Anlaufstelle für Familien: Wir haben unsere Vereinswebsite eingerichtet, auf der wir unsere Ziele, das Projekt ACCANTO und unsere Kontaktmöglichkeiten vorstellen."],
 do_h1="Gemeinsam füreinander sorgen.", do_lead="Gemeinsam können wir konkret etwas bewegen. Mit Il Futuro è di Tutti APS-ETS möchten wir Solidarität in konkrete Hilfe verwandeln: Familien unterstützen, Begleitung und psychologische Unterstützung anbieten, Selbstständigkeit und Inklusion fördern und neue Lebensperspektiven für Menschen mit Behinderungen schaffen, wenn ihre Angehörigen sie nicht mehr betreuen können (Dopo di Noi). Ihre Spende ermöglicht uns außerdem, DonorScribe zu pflegen und zu verbessern sowie weitere kostenlose, zugängliche und nützliche digitale Werkzeuge zu entwickeln. Wir möchten Projekte nicht nur für Menschen, sondern gemeinsam mit ihnen gestalten.",
))
T["es"].update(dict(
 ds_desc="DonorScribe: una herramienta gratuita de Il Futuro è di Tutti APS-ETS para transformar audio y vídeo en textos. Solicita tu licencia gratuita.",
 ds_eyebrow="Una herramienta gratuita de nuestra asociación", ds_h1="DonorScribe",
 ds_lead="Transforma archivos de audio y vídeo en textos que puedes leer, revisar y utilizar en tus actividades cotidianas. Para estudiar, trabajar, investigar y organizar tu información. DonorScribe es una herramienta que Il Futuro è di Tutti APS-ETS pone gratuitamente a tu disposición.",
 lic_free_line="Tu licencia es gratuita, aunque decidas no hacer una donación.",
 what_h="¿Qué puedes hacer con DonorScribe?", what_p1="",
 what_items=[("Transcribir","Transforma grabaciones de audio y vídeo en textos que puedes revisar y editar."),("Dictar y organizar","Trabaja con tus textos utilizando las funciones disponibles en la versión instalada."),("Traducir y subtitular","Haz que los contenidos sean más accesibles y supera las barreras lingüísticas.")],
 who_h="¿A quién va dirigido?", who_p="A estudiantes, docentes, investigadores, profesionales, asociaciones y cualquier persona que trabaje con audio, vídeo y textos. Revisa siempre los resultados generados automáticamente antes de utilizarlos para tomar decisiones importantes.",
 content_h="Tus contenidos", content_p="El procesamiento local se realiza en tu ordenador. Las funciones que utilizan servicios externos solo se activan cuando tú lo decides, previa información.",
 lic_h="Solicita tu licencia gratuita",
 lic_li=["Completa el formulario.","Verifica tus datos de contacto.","Recibe tu clave de activación.","Instala y activa DonorScribe."], lic_ol=True,
 lic_how="La clave es tuya, dones o no.",
 lic_how_p="Una instalación activa por licencia, transferible gratuitamente a otro ordenador. Puedes recibir tu licencia por correo electrónico o, si no dispones de una dirección de correo electrónico, a través de Telegram. Debes tener al menos 18 años para solicitar una licencia. Si eres menor de edad, pide a uno de tus padres o a tu representante legal que la solicite a su nombre. Si no haces una donación, recibirás tu clave en un plazo de 7 días naturales desde que completes la solicitud y verifiques tus datos de contacto. El envío está programado para el séptimo día, por correo electrónico o Telegram. La clave es la misma y todas las funciones son idénticas. No es obligatorio donar.",
 lic_form="Solicita tu licencia gratuita: formulario próximamente",
 pay_h="Una donación, un futuro compartido.", pay_intro="Elige libremente tu aportación.", pay_eyebrow="Donación voluntaria",
 bank_eyebrow="Sin comisiones de procesamiento de SumUp", bank_h="Transferencia bancaria",
 bank_p="Tu donación llega directamente a la cuenta bancaria de la asociación, sin las comisiones de procesamiento de SumUp. Tu banco o los posibles bancos intermediarios pueden aplicar sus propias comisiones, especialmente en transferencias internacionales o conversiones de divisas. Si no se deducen gastos bancarios o de intermediación, la asociación recibe el importe íntegro.",
 reason="Concepto", reason_v="Donación voluntaria DonorScribe",
 bank_note="No incluyas tu nombre, correo electrónico, teléfono ni otros datos personales en el concepto. Las transferencias se verifican mediante nuestro extracto bancario. Recibirás un mensaje de agradecimiento tras la verificación, siempre que dispongamos de datos de contacto asociados a tu donación.",
 card_h="Tarjeta mediante SumUp",
 cards=[("39","Donación recomendada","Transforma una herramienta útil en un gesto de solidaridad. Contribuye a los proyectos de la asociación, al mantenimiento y mejora de DonorScribe y al desarrollo de otras herramientas gratuitas."),
        ("50","Colaborador","Estar al lado de los demás. Gracias por ayudarnos a construir una red de escucha, orientación y apoyo a las familias."),
        ("80","Colaborador","Dar continuidad. Gracias por ayudarnos a dar continuidad a nuestros proyectos y promover nuevas oportunidades de autonomía e inclusión."),
        ("100","Colaborador","Construir el futuro. Gracias por fortalecer nuestro compromiso con las familias, el Dopo di Noi y la innovación.")],
 other_t="Elige libremente la cantidad que deseas aportar. Gracias por cada contribución, sea cual sea su importe.",
 sumup_off="Donar con SumUp: próximamente", sumup_note="El pago con tarjeta pasa por SumUp. La donación es distinta de la cuota de socio.",
 free="La clave es tuya, dones o no. El importe recomendado no es obligatorio. Puedes donar otra cantidad o decidir no donar. La clave es la misma y todas las funciones son idénticas. No es obligatorio donar.",
 sup_note="Los importes sugeridos son orientativos y no corresponden a la compra de prestaciones o funciones específicas. La denominación «Colaborador» es simbólica y no otorga la condición de socio, privilegios ni servicios adicionales.",
 imp_eyebrow="Lo que tus donaciones hacen posible", imp_h="Las donaciones contribuyen a los objetivos de nuestra asociación.",
 imp_items=["ACCANTO: escucha, orientación y acompañamiento.","Apoyo a las familias: apoyo psicológico, intercambio de experiencias y ayuda mutua.","Autonomía y derechos: acceso a oportunidades y proyectos de vida personalizados.","Dopo di Noi: perspectivas de autonomía y soluciones de vivienda con apoyo.","Investigación e innovación: nuevas posibilidades terapéuticas y asistenciales.","Tecnología accesible: DonorScribe y otras herramientas digitales gratuitas."],
 imp_note="Las donaciones contribuyen a los objetivos de la asociación, incluidos los costes razonables de mantenimiento y mejora de DonorScribe y el desarrollo de otras herramientas gratuitas. Queremos informar sobre los recursos recibidos, los gastos realizados y los resultados alcanzados, diferenciando los costes del software de las demás actividades de la asociación. Las donaciones recibidas, las posibles comisiones y los costes de captación de fondos se presentarán por separado. Actualizaremos periódicamente esta sección.",
 first_h="Nuestros primeros pasos",
 first_items=["Construir una comunidad de familias: nuestra asociación nace de la experiencia directa de las familias y del deseo de transformar dificultades individuales en respuestas compartidas.","Hacer los derechos más accesibles: hemos comenzado a preparar materiales informativos y herramientas para ayudar a las familias a orientarse en los procedimientos relativos al Proyecto de Vida individual, personalizado y participativo (Progetto di Vita).","Un punto de referencia accesible para las familias: hemos creado el sitio web de nuestra asociación, donde presentamos nuestros objetivos, el proyecto ACCANTO y las formas de contactar con nosotros."],
 do_h1="Cuidemos juntos de los demás.", do_lead="Juntos podemos marcar una diferencia real. En Il Futuro è di Tutti APS-ETS queremos transformar la solidaridad en respuestas concretas: apoyar a las familias, ofrecer acompañamiento y apoyo psicológico, promover la autonomía y la inclusión y construir nuevas perspectivas de futuro para las personas con discapacidad cuando sus familiares ya no puedan cuidarlas (Dopo di Noi). Tu donación también nos permite mantener y mejorar DonorScribe y desarrollar otras herramientas digitales gratuitas, accesibles y útiles. No queremos desarrollar proyectos únicamente para las personas, sino construirlos junto a ellas.",
))

# Attivazione: contatta il server senza inviare i contenuti (verificato dal coordinatore) + etichette link legali.
_srv = {"it":" L’attivazione della licenza contatta il nostro server, senza inviare i tuoi contenuti.",
        "en":" Activating your licence contacts our server, without sending your content.",
        "fr":" L’activation de la licence contacte notre serveur, sans envoyer vos contenus.",
        "de":" Die Aktivierung der Lizenz kontaktiert unseren Server, ohne Ihre Inhalte zu übertragen.",
        "es":" La activación de la licencia contacta con nuestro servidor, sin enviar tus contenidos."}
_lab = {"it":("Condizioni d’uso","Informativa privacy","Progetti e rendicontazione","da completare"),
        "en":("Terms of Use","Privacy Notice","Projects and financial reporting","to be completed"),
        "fr":("Conditions d’utilisation","Politique de confidentialité","Projets et rapports financiers","à compléter"),
        "de":("Nutzungsbedingungen","Datenschutzerklärung","Projekte und Finanzberichte","noch zu ergänzen"),
        "es":("Condiciones de uso","Política de privacidad","Proyectos y rendición de cuentas","por completar")}
for _l in LANGS:
    T[_l]["l_terms"], T[_l]["l_priv"], T[_l]["l_proj"], T[_l]["todo"] = _lab[_l]

# ---- v7 (revisione linguistica ChatGPT): formule di chiusura definitive e sezione contenuti rafforzata.
_v7 = {
"it": ("Prendiamoci cura degli altri, insieme.", "I tuoi contenuti restano tuoi", [
 ]),
"en": ("Let’s care for others, together.", "Your content stays yours", [
 ]),
"fr": ("Ensemble, prenons soin des autres.", "Vos contenus vous appartiennent", [
 ]),
"de": ("Gemeinsam für andere da sein.", "Ihre Inhalte bleiben Ihre Inhalte", [
 ]),
"es": ("Cuidemos juntos de los demás.", "Tus contenidos siguen siendo tuyos", [
 ]),
}
for _l,(_cl,_ch,_cp) in _v7.items():
    T[_l]["do_h1"] = _cl; T[_l]["closing"] = _cl
    T[_l]["content_h"] = _ch; T[_l]["content_p"] = "\n".join(_cp)

# ---- v7c superata da v7e: resta solo il taglio delle frasi sui 7 giorni dal testo v6 (lic_how_p).
_cut = {"it":" Se non doni,","en":" If you choose not to donate","fr":" Si vous ne faites pas de don","de":" Wenn Sie nicht spenden","es":" Si no haces una donación"}
for _l in LANGS:
    T[_l]["lic_how_p"] = T[_l]["lic_how_p"].split(_cut[_l])[0]

# ---- v7d (ChatGPT): passo 4 con «download», pulsante installer (disabilitato finché l'installer non è pubblicato).
_v7d = {"it":("Scarica, installa e attiva DonorScribe.","Scarica DonorScribe","Per Windows [VERSIONI SUPPORTATE]."),
        "en":("Download, install and activate DonorScribe.","Download DonorScribe","For Windows [VERSIONI SUPPORTATE]."),
        "fr":("Téléchargez, installez et activez DonorScribe.","Télécharger DonorScribe","Pour Windows [VERSIONI SUPPORTATE]."),
        "de":("Laden Sie DonorScribe herunter, installieren Sie es und aktivieren Sie es.","DonorScribe herunterladen","Für Windows [VERSIONI SUPPORTATE]."),
        "es":("Descarga, instala y activa DonorScribe.","Descargar DonorScribe","Para Windows [VERSIONI SUPPORTATE].")}
for _l,(_s4,_btn,_micro) in _v7d.items():
    T[_l]["lic_li"][3] = _s4; T[_l]["dl_btn"] = _btn; T[_l]["dl_micro"] = _micro

# ---- v7e (ChatGPT, decisione Rosa): licenza UGUALE PER TUTTI, chiave subito, donazione indipendente. Sostituisce v7c.
# Testi in testi_v7e.json (sezioni 1-3 di TESTI_v7e_licenza_uguale_5lingue.md). Nessun riferimento a 7 giorni o anticipo.
import json as _json, os
_v7e = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "testi_v7e.json"), encoding="utf-8"))
for _l in LANGS:
    d = _v7e[_l]; t = T[_l]
    for k in ("send_h","why_h","why_p","why_amounts","why_note","why_thanks"): t.pop(k, None)
    t["lic_how"] = d["how_h"]; t["lic_li"] = d["steps"]; t["send_p"] = d["send_p"]
    t["before_h"] = d["before_h"]; t["before_p"] = d["before_p"]
    t["pay_intro"] = d["pay_intro"]
    cap = lambda x: x[0].upper() + x[1:]
    t["cards"] = [(a, n, cap(d["card_txt"][i])) for i, (a, n, _x) in enumerate(t["cards"])]
    t["other_t"] = cap(d["card_txt"][4])
    t["sup_note"] = d["sup_note"]; t["bank_p"] = d["bank_p"]; t["bank_note"] = d["bank_note"]
    t["sumup_note"] = t["sumup_note"] + " " + d["sumup_nota"]
    t["free"] = d["free"]; t["dn_h"] = d["dn_h"]; t["dn_p"] = d["dn_p"]

# ---- Causale del bonifico (ChatGPT, CAUSALE_bonifico_5lingue.md): senza accenti, codice [RIFERIMENTO] alfanumerico senza dati personali.
_caus = {"it":"Erogazione liberale DonorScribe","en":"Voluntary donation DonorScribe","fr":"Don libre DonorScribe","de":"Freiwillige Spende DonorScribe","es":"Donacion voluntaria DonorScribe"}
for _l in LANGS:
    T[_l]["reason_v"] = _caus[_l] + " - [RIFERIMENTO]"
    T[_l]["bank_note"] = T[_l]["bank_note"].replace("Donazione liberale", _caus[_l])

# ---- Nota prudente sulle detrazioni (ChatGPT, DETRAZIONI_donazioni_Italia_estero_ChatGPT.md): sotto i metodi di pagamento.
_tax = {
"it":"In Italia, le erogazioni liberali agli enti del Terzo settore possono beneficiare di detrazioni o deduzioni alle condizioni di legge. Le agevolazioni negli altri Paesi dipendono dalla normativa locale e dalla tua situazione fiscale. Consulta il tuo consulente fiscale.",
"en":"In Italy, donations to Third Sector organisations may qualify for tax relief under applicable law. Tax benefits in other countries depend on local legislation and your tax circumstances. Please consult your tax adviser.",
"fr":"En Italie, les dons aux organismes du tiers secteur peuvent ouvrir droit à des avantages fiscaux sous certaines conditions. Dans les autres pays, ces avantages dépendent de la législation locale et de votre situation fiscale. Consultez votre conseiller fiscal.",
"de":"In Italien können Spenden an gemeinnützige Organisationen unter gesetzlichen Voraussetzungen steuerlich begünstigt sein. In anderen Ländern hängen die Vorteile vom örtlichen Steuerrecht und Ihrer steuerlichen Situation ab. Bitte wenden Sie sich an Ihren Steuerberater.",
"es":"En Italia, las donaciones a entidades del tercer sector pueden disfrutar de beneficios fiscales conforme a la legislación aplicable. En otros países, estos dependen de la normativa local y de tu situación fiscal. Consulta a tu asesor fiscal."}
for _l in LANGS: T[_l]["tax_note"] = _tax[_l]

# ---- Correzione di veridicità (coordinatore, 11/12): la verifica licenza invia anche nome dispositivo, segnale orologio e id avvisi letti.
# IT: formula A di VALUTAZIONE_LEGALE_APDS_ChatGPT.md §4. Altre lingue: segnaposto giallo finché non arrivano i testi di ChatGPT.
T["it"]["content_h"] = "I tuoi contenuti restano tuoi"
T["it"]["content_p"] = ("I tuoi audio, video e le tue trascrizioni restano sul tuo computer. L’associazione non li riceve e non raccoglie informazioni sulle tue trascrizioni o sulle funzioni che utilizzi.\n"
 "Il programma comunica con il nostro server per la gestione e la sicurezza della licenza, inviando alcune informazioni tecniche. Le eventuali segnalazioni sono sempre volontarie.\n"
 "[LINK: Scopri quali dati vengono trasmessi]")
for _l in ("en", "fr", "de", "es"):
    T[_l]["content_p"] = "[TESTO DA INSERIRE: sezione «I tuoi contenuti» corretta, in arrivo da ChatGPT]"

# ---- 12/12: telemetria tecnica FACOLTATIVA (decisione Rosa). Promessa pubblica IT da TESTI_CONSENSO_TELEMETRIA_IT_ChatGPT.md §4.
# Sostituisce la formula A. Niente «anonimo», niente frasi assolute. Nessuna policy rimborsi. Altre lingue: segnaposto finché ChatGPT non fornisce la promessa.
T["it"]["content_h"] = "I tuoi contenuti restano tuoi"
T["it"]["content_p"] = ("DonorScribe elabora i tuoi file direttamente sul computer, senza inviarli all’associazione. Oltre alle informazioni necessarie alla gestione della licenza, riceviamo rapporti sugli errori e statistiche tecniche soltanto se scegli di autorizzarli.\n"
 "Puoi cambiare idea quando vuoi, senza rinunciare ad alcuna funzionalità.\n"
 "[LINK: Informativa sulla privacy]")
for _l in ("en", "fr", "de", "es"):
    T[_l]["content_p"] = "[TESTO DA INSERIRE: promessa «I tuoi contenuti restano tuoi» con telemetria facoltativa, in arrivo da ChatGPT]"

# ---- Promessa pubblica 5 lingue (ChatGPT, PROMESSA_SITO_telemetria_5lingue_ChatGPT.md): sostituisce i segnaposto. FR/DE/ES da far rivedere a madrelingua.
T["it"]["content_h"] = 'I tuoi contenuti restano tuoi'
T["it"]["content_p"] = 'DonorScribe elabora i tuoi file direttamente sul computer, senza inviarli all’associazione. Oltre alle informazioni necessarie alla gestione della licenza, riceviamo rapporti sugli errori e statistiche tecniche soltanto se scegli di autorizzarli. Puoi cambiare idea quando vuoi, senza rinunciare ad alcuna funzione.' + "\n[LINK: Informativa sulla privacy]"
T["en"]["content_h"] = 'Your content stays yours'
T["en"]["content_p"] = 'DonorScribe processes your files directly on your computer, without sending them to our association. Apart from the information needed to manage your licence, we only receive error reports and technical statistics if you choose to authorise them. You can change your mind at any time without losing access to any features.' + "\n[LINK: Privacy notice]"
T["fr"]["content_h"] = 'Vos contenus restent les vôtres'
T["fr"]["content_p"] = 'DonorScribe traite vos fichiers directement sur votre ordinateur, sans les transmettre à notre association. En dehors des informations nécessaires à la gestion de votre licence, nous ne recevons des rapports d’erreur et des statistiques techniques que si vous choisissez de l’autoriser. Vous pouvez changer d’avis à tout moment, sans renoncer à aucune fonctionnalité.' + "\n[LINK: Politique de confidentialité]"
T["de"]["content_h"] = 'Ihre Inhalte bleiben bei Ihnen'
T["de"]["content_p"] = 'DonorScribe verarbeitet Ihre Dateien direkt auf Ihrem Computer, ohne sie an unseren Verein zu übermitteln. Neben den Informationen, die zur Verwaltung Ihrer Lizenz erforderlich sind, erhalten wir Fehlerberichte und technische Statistiken nur, wenn Sie dem ausdrücklich zustimmen. Sie können Ihre Entscheidung jederzeit ändern, ohne auf Funktionen verzichten zu müssen.' + "\n[LINK: Hinweise zum Datenschutz]"
T["es"]["content_h"] = 'Tus contenidos siguen siendo tuyos'
T["es"]["content_p"] = 'DonorScribe procesa tus archivos directamente en tu ordenador, sin enviarlos a nuestra asociación. Aparte de la información necesaria para gestionar tu licencia, solo recibimos informes de errores y estadísticas técnicas si decides autorizar su envío. Puedes cambiar de opinión en cualquier momento sin renunciar a ninguna función.' + "\n[LINK: Política de privacidad]"

# ---- Disponibilità territoriale (ChatGPT giro 12, TERRITORIALITA_5lingue_giro12_ChatGPT.md): USA esclusi (decisione Rosa 12/12).
# Qui: avviso (punto 3), testo per modulo/schermata (punto 2), dichiarazione di paese (punto 4). Il testo integrale (punto 1) va nelle condizioni d'uso.
import json as _json2
_terr = _json2.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "testi_territorialita.json"), encoding="utf-8"))
for _l in LANGS: T[_l].update(_terr[_l])

# ---- 12/12 decisione Rosa: lista bianca di 32 paesi (UE27 + NO, CH, UK, IS, LI); altri paesi su richiesta con valutazione manuale; USA, Cina e paesi sanzionati esclusi.
# Testo breve IT da LISTA_BIANCA_PAESI_e_IP_giro15_ChatGPT.md §6 (sostituisce l'avviso «non destinato agli Stati Uniti»). Altre lingue: segnaposto finché ChatGPT non le fornisce.
_ph = "[TESTO DA INSERIRE: avviso paesi (lista bianca), in arrivo da ChatGPT]"
_terr_it = "DonorScribe è gratuito e attualmente disponibile in alcuni paesi. Come piccola associazione di volontariato, estendiamo gradualmente la distribuzione nel rispetto delle nostre risorse e degli obblighi locali. Se il tuo paese non è incluso, puoi contattarci."
for _l in LANGS:
    T[_l]["terr_notice"] = T[_l]["terr_form"] = (_terr_it if _l == "it" else _ph)
    T[_l]["review_text"] = "[TESTO DA INSERIRE: richiesta in valutazione, in arrivo da ChatGPT]"

# giro 15 §1 (approvato da Rosa): frase sull'IP, 5 lingue
_IP = {
 "it": "Non conserviamo l’indirizzo IP nei nostri registri applicativi né nel database. Railway, il nostro fornitore di hosting, lo registra nei propri log tecnici. Per i dettagli, consulta l’informativa sulla privacy.",
 "en": "We do not retain your IP address in our application logs or database. Railway, our hosting provider, records it in its technical logs. See our privacy notice for details.",
 "fr": "Nous ne conservons pas votre adresse IP dans nos journaux applicatifs ni dans notre base de données. Railway, notre hébergeur, l’enregistre dans ses journaux techniques. Consultez notre politique de confidentialité pour en savoir plus.",
 "de": "Wir speichern Ihre IP-Adresse weder in unseren Anwendungsprotokollen noch in unserer Datenbank. Railway, unser Hosting-Anbieter, erfasst sie in seinen technischen Protokollen. Weitere Informationen finden Sie in unserer Datenschutzerklärung.",
 "es": "No conservamos tu dirección IP en nuestros registros de aplicación ni en nuestra base de datos. Railway, nuestro proveedor de alojamiento, la registra en sus registros técnicos. Consulta nuestra política de privacidad para más información.",
}
for _l, _s in _IP.items():
    T[_l]["ip_note"] = _s
    _p = T[_l]["content_p"].split("\n")
    T[_l]["content_p"] = "\n".join(_p[:-1] + [_s] + _p[-1:])

# giro 16 (ChatGPT, PAESI_TESTI_e_ESCLUSI_giro16): A=review_text, C=terr_form, D=terr_notice, dichiarazione e aiuto paese
_g16 = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "testi_paesi_giro16.json"), encoding="utf-8"))
for _l in LANGS: T[_l].update(_g16[_l])

# condizioni v6 (art. 12): tipo di uso obbligatorio. Testi in arrivo da ChatGPT (thread Pubblicare): segnaposto gialli.
for _l in LANGS:
    for _k in ("label", "personale", "professionale", "promiscuo", "err"):
        T[_l]["usage_" + _k] = "[TESTO DA INSERIRE: tipo di uso (%s), in arrivo da ChatGPT]" % _k

# giro 19 (ChatGPT, TESTI_tipo_uso_codice_5lingue.md): tipo di uso. Valori inviati al server invariati: personale/professionale/promiscuo.
_U = {'it': ('Tipo di utilizzo', 'Seleziona come intendi utilizzare DonorScribe.', 'Personale: uso privato, estraneo ad attività professionali o svolte per organizzazioni.', "Professionale: per lavoro, attività professionali o per conto di un'organizzazione.", "Promiscuo: uso personale e professionale, considerato professionale ai fini delle condizioni d'uso.", 'Seleziona il tipo di utilizzo per continuare.'), 'en': ('Type of use', 'Select how you intend to use DonorScribe.', 'Personal: private use unrelated to work, professional activities or organisations.', 'Professional: for work, professional activities or on behalf of an organisation.', 'Mixed: personal and professional use, treated as professional under the Terms of Use.', 'Please select a type of use to continue.'), 'fr': ("Type d'utilisation", 'Indiquez comment vous souhaitez utiliser DonorScribe.', 'Personnelle : usage privé, sans lien avec une activité professionnelle ou une organisation.', 'Professionnelle : pour le travail, une activité professionnelle ou pour une organisation.', "Mixte : usage personnel et professionnel, considéré comme professionnel selon les conditions d'utilisation.", "Veuillez sélectionner un type d'utilisation pour continuer."), 'de': ('Art der Nutzung', 'Wählen Sie aus, wie Sie DonorScribe nutzen möchten.', 'Privat: private Nutzung ohne Bezug zu beruflichen Tätigkeiten oder Organisationen.', 'Beruflich: für die Arbeit, berufliche Tätigkeiten oder im Auftrag einer Organisation.', 'Gemischt: private und berufliche Nutzung, gemäß den Nutzungsbedingungen als beruflich eingestuft.', 'Bitte wählen Sie eine Nutzungsart aus, um fortzufahren.'), 'es': ('Tipo de uso', 'Selecciona cómo deseas utilizar DonorScribe.', 'Personal: uso privado, ajeno a actividades profesionales o realizadas para organizaciones.', 'Profesional: para el trabajo, actividades profesionales o en nombre de una organización.', 'Mixto: uso personal y profesional, considerado profesional según las condiciones de uso.', 'Selecciona un tipo de uso para continuar.')}
for _l,(a,h,p,pr,mx,er) in _U.items():
    T[_l].update(usage_label=a, usage_help=h, usage_personale=p, usage_professionale=pr, usage_promiscuo=mx, usage_err=er)

# pagamento con carta (SumUp via server): errore generico. Testo in arrivo da ChatGPT (segnaposto giallo, visibile solo se si verifica un errore).
for _l in LANGS:
    T[_l]["pay_err"] = "[TESTO DA INSERIRE: errore pagamento con carta, in arrivo da ChatGPT]"

# giro 22 (ChatGPT, TESTI_SITO_pulsanti_donazione_5lingue.md): pulsante con importo, errore, Windows, altro importo (minimo 5 €, scelta del coordinatore)
_D = {'it': ('Dona {importo}', 'Consigliata', 'Altro importo', "Inserisci l'importo", 'Inserisci un importo valido di almeno 5 €.', 'Il pagamento non è andato a buon fine. Controlla il tuo conto prima di riprovare. Puoi anche donare tramite bonifico bancario, senza commissioni da parte nostra.', 'Windows 10 e 11 a 64 bit'), 'en': ('Donate {importo}', 'Suggested', 'Other amount', 'Enter amount', 'Please enter a valid amount of at least €5.', 'Your payment was unsuccessful. Please check your account before trying again. You can also donate by bank transfer, with no fees from us.', 'Windows 10 and 11 (64-bit)'), 'fr': ('Faire un don de {importo}', 'Suggéré', 'Autre montant', 'Saisissez le montant', "Saisissez un montant valide d'au moins 5 €.", "Votre paiement n'a pas abouti. Vérifiez votre compte avant de réessayer. Vous pouvez également faire un don par virement bancaire, sans frais de notre part.", 'Windows 10 et 11 (64 bits)'), 'de': ('{importo} spenden', 'Empfohlen', 'Anderer Betrag', 'Betrag eingeben', 'Bitte geben Sie einen gültigen Betrag von mindestens 5 € ein.', 'Ihre Zahlung war nicht erfolgreich. Bitte überprüfen Sie Ihr Konto, bevor Sie es erneut versuchen. Sie können auch per Banküberweisung spenden, ohne Gebühren unsererseits.', 'Windows 10 und 11 (64 Bit)'), 'es': ('Dona {importo}', 'Sugerida', 'Otro importe', 'Introduce el importe', 'Introduce un importe válido de al menos 5 €.', 'El pago no se ha completado. Comprueba tu cuenta antes de volver a intentarlo. También puedes donar mediante transferencia bancaria, sin comisiones por nuestra parte.', 'Windows 10 y 11 (64 bits)')}
for _l,(b,s,ol,ph,er,pe,win) in _D.items():
    T[_l].update(pay_btn=b, pay_sugg=s, other=ol, other_ph=ph, other_err=er, pay_err=pe, dl_micro=win)

# ---- 14/12/2026 (Rosa): il modulo web conferma solo con e-mail. Frasi senza Telegram, testi ChatGPT (Sol), 5 lingue.
import json as _json, os as _os, re as _re
_EMAIL_ONLY = {
 "it": ["Riceverai la licenza via e-mail.", "Conferma il tuo indirizzo e-mail seguendo le istruzioni nel messaggio di verifica.", "Se non hai un indirizzo e-mail, puoi chiedere a una persona di fiducia di scriverci:"],
 "en": ["You will receive your licence by email.", "Verify your email address by following the instructions in the verification email.", "If you do not have an email address, you can ask someone you trust to write to us:"],
 "fr": ["Vous recevrez votre licence par e-mail.", "Confirmez votre adresse e-mail en suivant les instructions du message de vérification.", "Si vous n’avez pas d’adresse e-mail, vous pouvez demander à une personne de confiance de nous écrire :"],
 "de": ["Sie erhalten Ihre Lizenz per E-Mail.", "Bestätigen Sie Ihre E-Mail-Adresse, indem Sie den Anweisungen in der Bestätigungs-E-Mail folgen.", "Wenn Sie keine E-Mail-Adresse haben, können Sie eine Vertrauensperson bitten, uns zu schreiben:"],
 "es": ["Recibirás tu licencia por correo electrónico.", "Verifica tu dirección de correo electrónico siguiendo las instrucciones del mensaje de verificación.", "Si no tienes una dirección de correo electrónico, puedes pedirle a una persona de confianza que nos escriba:"]}
for _l in LANGS:
    _s = T[_l]["lic_how_p"]
    _n = _re.sub(r"(?:^|(?<=\. ))[^.]*Telegram\.", _EMAIL_ONLY[_l][0], _s, count=1)
    assert "Telegram" not in _n, (_l, _n)
    T[_l]["lic_how_p"] = _n
    _li = list(T[_l]["lic_li"]); _li[1] = _EMAIL_ONLY[_l][1]; T[_l]["lic_li"] = _li
    T[_l]["lic_mail_note"] = _EMAIL_ONLY[_l][2]

# Schede di revisione dei testi italiani del sito (Rosa, 14/12/2026): solo italiano, solo schede PRONTO.
_it = T["it"]
# M11: apertura senza la frase finale
_lead_old = " DonorScribe è uno strumento che Il Futuro è di Tutti APS-ETS mette gratuitamente a tua disposizione."
assert _it["ds_lead"].endswith(_lead_old)
_it["ds_lead"] = _it["ds_lead"][: -len(_lead_old)]
# M12 / M18: pagina DonorScribe (apertura e riquadro licenza) «giovane associazione ... distribuzione geografica»; il modulo (M25) resta «piccola»
assert "piccola associazione di volontariato, amplia gradualmente la distribuzione geografica" in _it["terr_notice"]
_it["terr_notice_ds"] = _it["terr_notice"].replace("piccola associazione", "giovane associazione", 1)
# M02 / M03 / M08: finalità delle donazioni in Home, Cosa facciamo e Sostienici
_it["imp_site"] = dict(
    lead="Le tue donazioni sostengono progetti concreti per le persone con disabilità e le loro famiglie.",
    items=[
        ("ACCANTO:", "ascolto, orientamento e accompagnamento nei percorsi assistenziali, sociosanitari e amministrativi, anche attraverso la collaborazione con le istituzioni territoriali."),
        ("Sostegno alle famiglie:", "supporto psicologico, condivisione e mutuo aiuto per affrontare il carico assistenziale, emotivo e sociale quotidiano."),
        ("Autonomia e diritti:", "tutela dei diritti, accesso ai servizi e alle prestazioni, accompagnamento nella costruzione del Progetto di Vita individuale e personalizzato."),
        ("Dopo di Noi:", "promuovere percorsi di autonomia e soluzioni abitative assistite, costruendo un futuro dignitoso e sicuro anche quando i familiari non potranno più garantire assistenza."),
        ("Ricerca e innovazione terapeutica:", "promuovere la ricerca, l’innovazione biomedica e l’accesso a nuove opportunità terapeutiche e riabilitative, favorendo anche lo sviluppo di un centro di neuromodulazione attraverso collaborazioni dedicate."),
        ("Tecnologia accessibile:", "sviluppare e distribuire gratuitamente strumenti digitali a beneficio di studenti, ricercatori, professionisti e cittadini, rendendo la tecnologia un’opportunità per tutti."),
    ],
    bold="Sostenere l’associazione significa contribuire a migliorare la qualità della vita delle persone con disabilità grave, alleviare il carico delle famiglie e costruire un futuro che non lasci indietro nessuno.",
    close="Vogliamo rendere conto delle risorse ricevute, delle spese sostenute e dei risultati raggiunti.")
# M22 (pagina DonorScribe) e M24 (pagina Dona): rendicontazione abbreviata; M22 anche l'ultima voce
_it["imp_note_short"] = "Le donazioni sostengono le finalità dell’associazione, compresi i costi ragionevoli di mantenimento e miglioramento di DonorScribe e lo sviluppo di altri strumenti gratuiti. Vogliamo rendere conto delle risorse ricevute, delle spese sostenute e dei risultati raggiunti. Aggiorneremo periodicamente questa sezione."
assert _it["imp_items"][-1].startswith("Tecnologia accessibile")
_it["imp_items_ds"] = list(_it["imp_items"][:-1]) + ["Tecnologia accessibile: strumenti digitali gratuiti."]
# M05: «I primi passi che abbiamo compiuto» nella sola pagina Chi siamo
_it["first_about"] = [
    ("Costituzione dell’associazione:", "abbiamo ottenuto l’iscrizione al Registro Unico Nazionale del Terzo Settore (RUNTS) a settembre 2026 come associazione di promozione sociale, dotandoci degli strumenti amministrativi e operativi necessari per perseguire le nostre finalità."),
    ("Costruzione di una comunità di famiglie:", "stiamo già affiancando una ventina di famiglie del territorio, trasformando le difficoltà affrontate individualmente in percorsi di sostegno, condivisione e collaborazione."),
    ("Dialogo con le istituzioni:", "abbiamo avviato interlocuzioni con l’assessorato regionale alle Politiche sociali e con i sindaci del nostro territorio, nella prospettiva di instaurare un rapporto di collaborazione e convenzionamento."),
    ("Tutela dei diritti e Progetto di Vita:", "stiamo predisponendo materiali informativi e accompagnando concretamente le famiglie nelle pratiche amministrative, nell’accesso ai servizi e nei percorsi relativi al Progetto di Vita individuale e al Dopo di Noi."),
    ("Comunicazione e accessibilità:", "abbiamo realizzato il sito istituzionale dell’associazione per far conoscere le nostre finalità, presentare il progetto ACCANTO e offrire alle famiglie un punto di riferimento facilmente accessibile."),
    ("Innovazione e raccolta fondi:", "abbiamo avviato lo sviluppo di software gratuiti con l’obiettivo di offrire strumenti concretamente utili alla collettività e promuovere una raccolta fondi basata sulle donazioni volontarie."),
]

# Schede DA CONFERMARE decise da Rosa (14/12/2026, sera): solo italiano.
# M17: la chiave arriva al recapito verificato (non c'è più un «canale» da scegliere)
assert _it["send_p"][0].endswith(", tramite il canale che hai confermato.")
_it["send_p"] = [_it["send_p"][0].replace(", tramite il canale che hai confermato.", "."), *_it["send_p"][1:]]
# M13: funzioni (opzioni da usare anche con strumenti esterni o previste in futuro, decisione Rosa)
_it["what_items"] = [
    ("Trascrivere", "Trasforma singolarmente o in blocco sequenziale registrazioni audio, video e fonti web in testi, che potrai eventualmente rielaborare e riassumere con l’intelligenza artificiale. Puoi anche utilizzare i sottotitoli già pronti dei siti web."),
    ("Dettare e organizzare", "Detta al microfono, acquisisci l’audio del PC, lavora con i tuoi contenuti testuali."),
    ("Convertire", "Converti i formati audio e video."),
]
# M14
_a = "Verifica sempre i risultati automatici"
assert _a in _it["who_p"]
_it["who_p"] = _it["who_p"].replace(_a, "Come avviene anche per i prodotti commerciali, verifica sempre i risultati automatici")
# M15: «I tuoi contenuti restano tuoi» (resta la scelta facoltativa; senza Railway)
_cp = _it["content_p"].split("\n")
assert _cp[0].startswith("DonorScribe elabora i tuoi file") and "Railway" in _cp[1] and _cp[2].startswith("[LINK")
_cp[0] = "DonorScribe elabora i tuoi file direttamente sul computer, senza inviarli all’associazione. Oltre alle informazioni necessarie alla gestione della licenza, è tuo interesse inviare automaticamente rapporti sugli errori e statistiche tecniche che ci permettono di aggiornare e migliorare il programma: ma soltanto se scegli di autorizzarli. Puoi cambiare idea quando vuoi, senza rinunciare ad alcuna funzione."
_cp[1] = "Non conserviamo l’indirizzo IP nei nostri registri applicativi né nel database. Per i dettagli, consulta l’informativa sulla privacy."
_it["content_p"] = "\n".join(_cp)
# M27: stessa frase nel modulo (la terr/IP è nel testo del riquadro: vedi sotto)
# M30: conferma della richiesta, solo e-mail
_it["review_text"] = "Grazie! Abbiamo ricevuto la tua richiesta. Per ricevere la chiave di licenza via e-mail, conferma il tuo indirizzo seguendo le istruzioni nel messaggio che ti abbiamo inviato.\nDonare è facoltativo e non accelera né condiziona la consegna della chiave.\nContatti: donorscribe.licenza@ilfuturoeditutti.it"
# M04: «I primi passi» in Cosa facciamo (le voci di Chi siamo, senza la costituzione dell'associazione)
_it["first_work"] = [x for x in _it["first_about"] if not x[0].startswith("Costituzione")]
_it["ip_note"] = "Non conserviamo l’indirizzo IP nei nostri registri applicativi né nel database. Per i dettagli, consulta l’informativa sulla privacy."   # M27

# ---- Design System IFEDT (mandato Emotionraising 14/12/2026), revisione: schede donatore in italiano (testi del mandato, scritti da ChatGPT).
# Le altre lingue restano con i testi attuali finché ChatGPT non consegna le traduzioni.
T["it"]["emo_tiers"] = [  # (importo, titolo simbolico, messaggio, icona, tonalità)  — 80 € al posto di 75 € (decisione di Rosa)
    ("39", "Amico del Futuro", "Ogni grande cambiamento nasce da un gesto di generosità.", "sprout", "green"),
    ("50", "Alleato del Futuro", "Al nostro fianco, per aprire nuove possibilità.", "heart-handshake", "blue"),
    ("80", "Costruttore del Futuro", "Aiutaci a trasformare la speranza in opportunità concrete.", "hand-heart", "purple"),
    ("100", "Artefice del Futuro", "Contribuisci a costruire un domani senza esclusioni.", "sun", "gold"),
]
T["it"]["emo_more"] = "Altre possibilità di sostegno"
T["it"]["emo_tiers_more"] = [
    ("150", "Custode del Futuro", "Sostieni il diritto di ogni persona a progettare la propria vita.", "shield-check", "teal"),
    ("250", "Ambasciatore del Futuro", "Dai forza a una visione di inclusione, dignità e libertà.", "flag", "indigo"),
    ("500", "Pilastro del Futuro", "Contribuisci a rendere solidi e duraturi i nostri progetti.", "landmark", "brown"),
    ("1000", "Mecenate del Futuro", "Sostieni la nascita di nuove opportunità per le generazioni di domani.", "gem", "amber"),
    ("5000", "Visionario del Futuro", "Aiutaci a realizzare oggi ciò che domani potrà cambiare molte vite.", "sparkles", "violet"),
]
T["it"]["emo_other"] = ("Un dono dal cuore", "Qualunque sia il tuo contributo, fai parte del nostro futuro.")
# i titoli sono simbolici (frase del mandato, §6): sostituisce la nota sulla denominazione «Sostenitore»
T["it"]["sup_note_emo"] = "Gli importi sono suggerimenti e non corrispondono all’acquisto di specifiche prestazioni o funzionalità. I titoli sono simbolici: nessuna qualifica associativa, privilegio, prestazione o obbligo deriva dal titolo."

# Traduzioni dei riconoscimenti (ChatGPT Sol, 15/12/2026, chat «! Nomi per donazioni»). DE con «ß» come nel resto del sito.
_EMO_I = {"39": ("sprout", "green"), "50": ("heart-handshake", "blue"), "80": ("hand-heart", "purple"), "100": ("sun", "gold"),
          "150": ("shield-check", "teal"), "250": ("flag", "indigo"), "500": ("landmark", "brown"), "1000": ("gem", "amber"), "5000": ("sparkles", "violet")}
_EMO = {
 "en": ("""39 | Friend of the Future | Every great change begins with an act of generosity.
50 | Ally of the Future | By our side, opening up new possibilities.
80 | Builder of the Future | Help us turn hope into real opportunities.
100 | Shaper of the Future | Help build a tomorrow where no one is left out.
150 | Guardian of the Future | Support everyone's right to shape their own life.
250 | Champion of the Future | Give strength to a vision of inclusion, dignity and freedom.
500 | Pillar of the Future | Help us build strong and lasting projects.
1000 | Benefactor of the Future | Support new opportunities for future generations.
5000 | Visionary of the Future | Help us create today what could change many lives tomorrow.""",
  ("A Gift from the Heart", "Whatever your contribution, you are part of our future."), "More ways to support us",
  "The amounts are suggestions and do not constitute payment for specific services or features. The titles are symbolic: they confer no membership status, privileges, services or obligations."),
 "fr": ("""39 | Ami de l’avenir | Tout grand changement commence par un geste de générosité.
50 | Allié de l’avenir | À nos côtés, pour ouvrir de nouvelles possibilités.
80 | Bâtisseur de l’avenir | Aidez-nous à transformer l’espoir en possibilités concrètes.
100 | Artisan de l’avenir | Contribuez à construire un avenir sans exclusion.
150 | Gardien de l’avenir | Soutenez le droit de chacun à construire son propre projet de vie.
250 | Porteur d’avenir | Donnez de la force à une vision d’inclusion, de dignité et de liberté.
500 | Pilier de l’avenir | Contribuez à rendre nos projets solides et durables.
1000 | Mécène de l’avenir | Soutenez l’émergence de nouvelles possibilités pour les générations futures.
5000 | Visionnaire de l’avenir | Aidez-nous à réaliser aujourd’hui ce qui pourrait changer de nombreuses vies demain.""",
  ("Un don du cœur", "Quelle que soit votre contribution, vous faites partie de notre avenir."), "D’autres façons de nous soutenir",
  "Les montants sont indicatifs et ne correspondent pas à l’achat de prestations ou de fonctionnalités spécifiques. Les titres sont symboliques : ils ne confèrent ni qualité de membre, ni privilège, ni prestation, ni obligation."),
 "de": ("""39 | Freund der Zukunft | Jede große Veränderung beginnt mit einer Geste der Großzügigkeit.
50 | Weggefährte der Zukunft | An unserer Seite, um neue Möglichkeiten zu eröffnen.
80 | Wegbereiter der Zukunft | Helfen Sie uns, Hoffnung in konkrete Chancen zu verwandeln.
100 | Gestalter der Zukunft | Helfen Sie mit, eine Zukunft ohne Ausgrenzung zu gestalten.
150 | Hüter der Zukunft | Unterstützen Sie das Recht jedes Menschen, sein Leben selbst zu gestalten.
250 | Fürsprecher der Zukunft | Stärken Sie eine Vision von Inklusion, Würde und Freiheit.
500 | Säule der Zukunft | Helfen Sie uns, unsere Projekte nachhaltig zu stärken.
1000 | Förderer der Zukunft | Unterstützen Sie neue Chancen für kommende Generationen.
5000 | Visionär der Zukunft | Helfen Sie uns, heute zu verwirklichen, was morgen viele Leben verändern könnte.""",
  ("Ein Geschenk von Herzen", "Wie hoch Ihr Beitrag auch ist, Sie sind Teil unserer Zukunft."), "Weitere Möglichkeiten, uns zu unterstützen",
  "Die Beträge sind Vorschläge und stellen keinen Kauf bestimmter Leistungen oder Funktionen dar. Die Bezeichnungen sind symbolisch: Aus ihnen ergeben sich weder eine Vereinsmitgliedschaft noch Privilegien, Leistungen oder Verpflichtungen."),
 "es": ("""39 | Amigo del futuro | Todo gran cambio comienza con un gesto de generosidad.
50 | Aliado del futuro | A nuestro lado, para abrir nuevas posibilidades.
80 | Constructor del futuro | Ayúdanos a transformar la esperanza en oportunidades concretas.
100 | Artífice del futuro | Contribuye a construir un mañana sin exclusiones.
150 | Guardián del futuro | Apoya el derecho de cada persona a diseñar su propia vida.
250 | Impulsor del futuro | Da fuerza a una visión de inclusión, dignidad y libertad.
500 | Pilar del futuro | Contribuye a que nuestros proyectos sean sólidos y duraderos.
1000 | Mecenas del futuro | Apoya el nacimiento de nuevas oportunidades para las generaciones futuras.
5000 | Visionario del futuro | Ayúdanos a hacer realidad hoy lo que mañana podría cambiar muchas vidas.""",
  ("Un regalo de corazón", "Sea cual sea tu aportación, formas parte de nuestro futuro."), "Más formas de apoyarnos",
  "Los importes son orientativos y no corresponden a la compra de prestaciones o funcionalidades específicas. Los títulos son simbólicos: no otorgan la condición de socio ni implican privilegios, prestaciones u obligaciones."),
}
for _l, (_rows, _other, _more, _note) in _EMO.items():
    _t = []
    for _r in _rows.split("\n"):
        _a, _n, _m = [x.strip() for x in _r.split("|")]
        _t.append((_a, _n, _m) + _EMO_I[_a])
    T[_l]["emo_tiers"], T[_l]["emo_tiers_more"] = _t[:4], _t[4:]
    T[_l]["emo_other"], T[_l]["emo_more"], T[_l]["sup_note_emo"] = _other, _more, _note
    assert len(_t) == 9

# Scheda «primi passi» M05 (Chi siamo, Dona) e M04 (Cosa facciamo = M05 senza la «Costituzione») nelle altre lingue: ChatGPT Sol, 15/12/2026.
# La data del RUNTS è settembre 2026 (determinazione n. 1131 dell'11/09/2026, confermata da Rosa).
import json as _json, os as _os
for _l, _items in _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "testi_primi_passi.json"), encoding="utf-8")).items():
    T[_l]["first_about"] = [tuple(x) for x in _items]
    T[_l]["first_work"] = [tuple(x) for x in _items[1:]]
