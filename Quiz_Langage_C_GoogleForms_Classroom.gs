/**
 * Générateur automatique de Quiz Google Forms (compatible Google Classroom)
 * Thème : Fondamentaux du Langage C — BTS CIEL 1re Année (20 questions / 20 points)
 * Source des questions : sélection issue des leçons C de lucidar.me
 *
 * MODE D'EMPLOI :
 * 1. Ouvrir https://script.google.com et cliquer sur "Nouveau projet".
 * 2. Remplacer tout le contenu par ce script et enregistrer (Ctrl+S).
 * 3. Cliquer sur "Exécuter" (fonction : creerQuizLangageC) et autoriser l'accès à Google Forms.
 * 4. Récupérer l'URL du formulaire dans le journal d'exécution (ou dans Google Drive).
 * 5. Dans Google Classroom : Créer un devoir -> Ajouter depuis Google Drive -> activer "Importation des notes".
 */

function creerQuizLangageC() {
  const form = FormApp.create('Quiz BTS CIEL 1 — Fondamentaux du Langage C (20 pts)');
  form.setDescription(
    'Évaluation formative sur les bases du langage C : variables, types, printf/scanf, ' +
    'conditions (if/else, switch), boucles (for, while, do...while), fonctions et portée des variables.\n\n' +
    'Barème : 20 questions — 1 point par question (attention : certaines questions acceptent plusieurs réponses).'
  );

  // Configuration mode Quiz compatible Google Classroom
  form.setIsQuiz(true);
  form.setCollectEmail(true);
  form.setLimitOneResponsePerUser(true);
  form.setShowLinkToRespondAgain(false);
  form.setProgressBar(true);

  const questions = [
    // ==================== PARTIE 1 : VARIABLES, TYPES & E/S ====================
    {
      section: 'Partie 1 — Variables, types et entrées/sorties (printf / scanf)',
      type: 'checkbox',
      title: 'Q1. Quels sont les types de variables valides en C ? (Plusieurs réponses possibles)',
      choices: [
        ['int', true],
        ['char', true],
        ['real', false],
        ['float', true]
      ],
      feedbackOk: 'Bravo ! En C, les nombres décimaux sont appelés des flottants (float, double) ; le type "real" n\'existe pas.',
      feedbackKo: 'En C, les types valides ici sont int, char et float (le type "real" n\'existe pas).'
    },
    {
      type: 'multiple',
      title: 'Q2. Quel nom de variable est correct en C ?',
      choices: [
        ['nb-player', false],
        ['7_nains', false],
        ['_maVariable', true],
        ['ma.variable', false]
      ],
      feedbackOk: 'Bravo ! Un identifiant C ne contient que lettres, chiffres et tirets bas (_), et ne doit jamais commencer par un chiffre.',
      feedbackKo: 'Un nom de variable ne peut pas contenir "-" ou ".", ni commencer par un chiffre. Seul "_maVariable" est valide.'
    },
    {
      type: 'multiple',
      title: 'Q3. Qu\'affiche le programme suivant ?\n\nint zero;\nprintf("%d", zero);',
      choices: [
        ['Ça ne compile pas', false],
        ['Rien', false],
        ['0', false],
        ['On ne peut pas savoir', true]
      ],
      feedbackOk: 'Bravo ! Une variable locale non initialisée contient une valeur indéterminée (ce qui se trouvait avant en mémoire).',
      feedbackKo: 'En C, une variable locale non initialisée ne vaut PAS 0 par défaut : son contenu est imprévisible.'
    },
    {
      type: 'multiple',
      title: 'Q4. Pour mémoriser un nombre entre -100 et +100, quel est l\'intérêt d\'utiliser un double plutôt qu\'un float ?',
      choices: [
        ['Il n\'y a aucun intérêt.', false],
        ['Le double est plus rapide.', false],
        ['Le double est plus précis.', true],
        ['Le double prend moins de place en mémoire.', false]
      ],
      feedbackOk: 'Bravo ! Un double (8 octets) offre bien plus de chiffres significatifs qu\'un float (4 octets).',
      feedbackKo: 'Le double occupe 8 octets contre 4 pour le float : son avantage est une meilleure précision.'
    },
    {
      type: 'multiple',
      title: 'Q5. Qu\'affiche ce code ?\n\nprintf("%.2f", 123.456);',
      choices: [
        ['23', false],
        ['23.456', false],
        ['123.45', false],
        ['123.46', true]
      ],
      feedbackOk: 'Bravo ! %.2f affiche 2 chiffres après la virgule en arrondissant au plus proche.',
      feedbackKo: '%.2f arrondit à 2 décimales : 123.456 s\'affiche 123.46.'
    },
    {
      type: 'multiple',
      title: 'Q6. Qu\'affiche ce code ?\n\nprintf("%06X", 0xacdc);',
      choices: [
        ['acdc', false],
        ['044252', false],
        ['00acdc', false],
        ['00ACDC', true]
      ],
      feedbackOk: 'Bravo ! %06X affiche en hexadécimal majuscule sur 6 caractères minimum, complété par des zéros à gauche.',
      feedbackKo: 'X majuscule = hexadécimal en majuscules, et 06 = largeur 6 complétée par des zéros -> 00ACDC.'
    },
    {
      type: 'multiple',
      title: 'Q7. Quelle syntaxe est correcte pour saisir un entier dans la variable age ?',
      choices: [
        ['scanf("Entrez votre âge : %d", &age);', false],
        ['scanf("%d", age);', false],
        ['scanf("%d", &age);', true],
        ['scanf(age);', false]
      ],
      feedbackOk: 'Bravo ! Le message d\'invite se met dans printf(), et scanf() attend le format suivi de &age.',
      feedbackKo: 'La syntaxe correcte est scanf("%d", &age); (sans texte d\'invite et avec le &).'
    },
    {
      type: 'checkbox',
      title: 'Q8. Dans un scanf, pourquoi le & est-il important avant la variable ? (Plusieurs réponses possibles)',
      choices: [
        ['Il n\'y a pas d\'explication, c\'est la syntaxe du scanf.', false],
        ['C\'est un ET logique bit à bit.', false],
        ['La fonction scanf attend un pointeur (l\'adresse mémoire).', true],
        ['C\'est pour que la fonction scanf puisse écrire dans la variable.', true]
      ],
      feedbackOk: 'Bravo ! & transmet l\'adresse mémoire (un pointeur) de la variable afin que scanf puisse y écrire la valeur saisie.',
      feedbackKo: 'scanf a besoin de l\'adresse mémoire (pointeur) de la variable pour pouvoir modifier son contenu.'
    },

    // ==================== PARTIE 2 : CONDITIONS ====================
    {
      section: 'Partie 2 — Structures conditionnelles (if / else, intervalles, switch)',
      type: 'multiple',
      title: 'Q9. Qu\'affiche le code suivant ?\n\nif (0);\n    printf("Crac");\nprintf("Boum");',
      choices: [
        ['Rien', false],
        ['Crac', false],
        ['Boum', false],
        ['CracBoum', true]
      ],
      feedbackOk: 'Bravo ! Le point-virgule juste après if (0); termine le if avec une instruction vide : les deux printf s\'exécutent.',
      feedbackKo: 'Attention au piège du point-virgule après if (0); ! Il clôt le if, donc Crac et Boum s\'affichent tous les deux.'
    },
    {
      type: 'multiple',
      title: 'Q10. Comment tester si un entier a est compris entre 12 et 52 inclus ?',
      choices: [
        ['if (12<=a<=52)', false],
        ['if (12<a && a<52)', false],
        ['if (12<=a && a<=52)', true],
        ['if (12<a || a<52)', false]
      ],
      feedbackOk: 'Bravo ! En C, il faut combiner deux comparaisons avec l\'opérateur ET logique (&&).',
      feedbackKo: 'En C, 12<=a<=52 est évalué comme (12<=a)<=52 (toujours vrai). Il faut écrire if (12<=a && a<=52).'
    },
    {
      type: 'multiple',
      title: 'Q11. Comment tester si un entier a n\'est PAS compris dans l\'intervalle [12 ; 52] ?',
      choices: [
        ['if (a<12 || a>52)', true],
        ['if (a<=12 || a>=52)', false],
        ['if (12<=a || a>=52)', false],
        ['if (a<=12 && a>=52)', false]
      ],
      feedbackOk: 'Bravo ! En dehors de [12 ; 52] signifie strictement inférieur à 12 OU strictement supérieur à 52.',
      feedbackKo: 'Pour exclure les bornes 12 et 52, il faut des inégalités strictes reliées par OU : if (a<12 || a>52).'
    },
    {
      type: 'multiple',
      title: 'Q12. Quelle syntaxe permet de tester un intervalle (ex. de 16 à 20) dans un switch...case standard en C ?',
      choices: [
        ['case [16:20] :', false],
        ['case 16<=note<=20 :', false],
        ['case 16<=note && note<=20 :', false],
        ['Ce n\'est pas possible', true]
      ],
      feedbackOk: 'Bravo ! Un switch...case en C standard teste uniquement des constantes entières exactes (pour un intervalle, on utilise if/else).',
      feedbackKo: 'En C standard, case n\'accepte que des valeurs constantes exactes, pas des intervalles.'
    },

    // ==================== PARTIE 3 : BOUCLES ====================
    {
      section: 'Partie 3 — Structures répétitives (do...while, while, for)',
      type: 'multiple',
      title: 'Q13. Que doit saisir l\'utilisateur pour sortir de cette boucle ?\n\nint x;\ndo {\n    scanf("%d", &x);\n} while (x<0 || x>100);',
      choices: [
        ['C\'est une boucle infinie.', false],
        ['Un nombre entre 0 et 100 inclus.', true],
        ['Un nombre entre 0 et 100 exclus.', false],
        ['Un nombre plus petit que 0 ou plus grand que 100.', false]
      ],
      feedbackOk: 'Bravo ! La boucle continue tant que x est hors de [0 ; 100], donc on sort dès que x est entre 0 et 100 inclus.',
      feedbackKo: 'On reste dans la boucle si x<0 OU x>100 ; on en sort donc avec un nombre entre 0 et 100 inclus.'
    },
    {
      type: 'checkbox',
      title: 'Q14. Quels codes permettent de créer une boucle infinie en C ? (Plusieurs réponses possibles)',
      choices: [
        ['while(0);', false],
        ['while(1);', true],
        ['while(0) {}', false],
        ['while(1) {}', true]
      ],
      feedbackOk: 'Bravo ! En C, 1 signifie vrai (condition toujours vérifiée), très utilisé sur microcontrôleurs.',
      feedbackKo: 'En C, 0 = faux et 1 = vrai. Les boucles infinies sont donc while(1); et while(1) {}.'
    },
    {
      type: 'multiple',
      title: 'Q15. Qu\'affiche le code suivant ?\n\nint x = 2;\nwhile (x > 8) {\n    printf("%d ", x++);\n}',
      choices: [
        ['Rien', true],
        ['2 3 4 5 6 7', false],
        ['3 4 5 6 7 8', false],
        ['2 3 4 5 6 7 8', false]
      ],
      feedbackOk: 'Bravo ! Dans une boucle while, le test est évalué avant d\'entrer : 2 > 8 est faux, donc rien ne s\'affiche.',
      feedbackKo: 'La condition x > 8 est fausse dès le départ (x vaut 2) : le corps de la boucle while n\'est jamais exécuté.'
    },
    {
      type: 'multiple',
      title: 'Q16. Qu\'affiche le code suivant ?\n\nfor (int i = 0; i < 5; i++)\n    printf("%d ", i);',
      choices: [
        ['1 2 3 4', false],
        ['0 1 2 3 4', true],
        ['1 2 3 4 5', false],
        ['0 1 2 3 4 5', false]
      ],
      feedbackOk: 'Bravo ! i démarre à 0 et la boucle s\'arrête dès que i vaut 5 (condition i < 5).',
      feedbackKo: 'i commence à 0 et la condition est strictement inférieure à 5 : le programme affiche 0 1 2 3 4.'
    },
    {
      type: 'checkbox',
      title: 'Q17. Pour attendre qu\'un capteur change d\'état, quelle(s) boucle(s) peut-on utiliser ? (Plusieurs réponses possibles)',
      choices: [
        ['une boucle for', false],
        ['une boucle do..while', true],
        ['une boucle while', true],
        ['autre chose qu\'une boucle', false]
      ],
      feedbackOk: 'Bravo ! On ne connaît pas à l\'avance le nombre d\'itérations : while ou do...while sont adaptées.',
      feedbackKo: 'Le nombre d\'itérations étant inconnu, on utilise while ou do...while (et non for).'
    },

    // ==================== PARTIE 4 : FONCTIONS & PORTÉE ====================
    {
      section: 'Partie 4 — Fonctions et portée des variables (locales / globales)',
      type: 'checkbox',
      title: 'Q18. Le prototype d\'une fonction... (Plusieurs réponses possibles)',
      choices: [
        ['informe le compilateur sur le nom, le retour et les paramètres de la fonction', true],
        ['contient le code de la fonction', false],
        ['se termine par un point-virgule', true],
        ['est un commentaire inutile à l\'exécution', false]
      ],
      feedbackOk: 'Bravo ! Le prototype déclare la signature de la fonction avant main() et se termine par un point-virgule.',
      feedbackKo: 'Le prototype annonce la signature au compilateur et se termine par ";", sans contenir le corps de la fonction.'
    },
    {
      type: 'multiple',
      title: 'Q19. Considérons une fonction max() qui retourne le plus grand de deux entiers. Qu\'affiche ce code ?\n\nint x;\nx = max(10, max(5, 12));\nprintf("%d", x);',
      choices: [
        ['Le code ne compile pas', false],
        ['5', false],
        ['10', false],
        ['12', true]
      ],
      feedbackOk: 'Bravo ! max(5, 12) retourne 12, puis max(10, 12) retourne 12.',
      feedbackKo: 'Un appel de fonction peut être passé en paramètre : max(5, 12) vaut 12, puis max(10, 12) vaut 12.'
    },
    {
      type: 'multiple',
      title: 'Q20. Qu\'affiche le programme suivant ?\n\n#include <stdio.h>\nint fct(int n);\n\nint main(void) {\n  int n = 7;\n  fct(n);\n  printf("n = %d", n);\n  return 0;\n}\n\nint fct(int n) {\n  return n - 1;\n}',
      choices: [
        ['n = 5', false],
        ['n = 6', false],
        ['n = 7', true],
        ['Le programme ne compile pas', false]
      ],
      feedbackOk: 'Bravo ! La variable n de fct() est locale (passage par valeur) et la valeur retournée (6) n\'est pas stockée dans le n de main().',
      feedbackKo: 'fct(n) reçoit une copie locale de n et renvoie 6, mais main() n\'affecte pas ce retour à n : n reste donc égal à 7.'
    }
  ];

  // Construction des sections et questions dans Google Forms
  questions.forEach(function (q) {
    if (q.section) {
      form.addPageBreakItem().setTitle(q.section);
    }

    let item;
    if (q.type === 'checkbox') {
      item = form.addCheckboxItem();
    } else {
      item = form.addMultipleChoiceItem();
    }

    item.setTitle(q.title);
    item.setRequired(true);
    item.setPoints(1);

    const formChoices = q.choices.map(function (c) {
      return item.createChoice(c[0], c[1]);
    });
    item.setChoices(formChoices);

    item.setFeedbackForCorrect(
      FormApp.createFeedback().setText(q.feedbackOk).build()
    );
    item.setFeedbackForIncorrect(
      FormApp.createFeedback().setText(q.feedbackKo).build()
    );
  });

  Logger.log('=== QUIZ CRÉÉ AVEC SUCCÈS ===');
  Logger.log('Lien édition (enseignant) : ' + form.getEditUrl());
  Logger.log('Lien réponse (élèves)     : ' + form.getPublishedUrl());
}
