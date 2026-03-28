import unidecode

def process_search(search, categories):

    # Normalizar texto: quitar espacios, pasar a minúsculas y quitar tildes
    search = unidecode.unidecode(search.strip().lower())
    search = ' '.join(search.split())

    # Dividir en palabras
    terms = search.split()

    for i in range(len(terms)):
        # Palabras que indican kilos
        if ('kilo' in terms[i] or 'kg' in terms[i]) and terms[i].isalpha():
            terms[i] = 'kg'

        # Kilos pegados a números (20kg, 5kilos)
        if ('kilo' in terms[i] or 'kg' in terms[i]) and not terms[i].isalpha() and not terms[i].isdigit():
            numbers = []
            number = ''
            for p in terms[i]:
                if p.isdigit() or p == '.':
                    number += p
                else:
                    numbers.append(number)
                    number = ''
            numbers.append(number)
            terms.extend(numbers)
            terms[i] = ''

        # Reemplazar comas por puntos para floats
        terms[i] = terms[i].replace(',', '.')

    # Limpiar términos de caracteres raros
    for i in range(len(terms)):
        try:
            float(terms[i])
        except:
            if not terms[i].isalnum():
                terms[i] = ''.join([c for c in terms[i] if c.isalnum()])

    # Reglas de corrección de términos
    rules = {
        'rodilleras': ['rodill'],
        'coderas': ['cod'],
        'estructura': ['maquina'],
        'gorilla': ['gorila'],
        'inclinado': ['inclinado'],
        'plano': ['plano'],
        'banco': ['banca'],
        'agarre': ['agarre', 'ganch', 'agarra'],
        'banda': ['liga','elastic'],
        'topes': ['tope','cierre','seguro','seguridad'],
        'mancuerna': ['pesa','mancu'],
        'kettlebell': ['ruso', 'rusa','ketlebel']
    }

    # Aplicar reglas a cada término
    for i in range(len(terms)):
        for new_value, patterns in rules.items():
            for pattern in patterns:
                if pattern in terms[i]:
                    terms[i] = new_value
                    break

    # Ajustar según categorías (poner en singular)
    for i in range(len(terms)):
        for category in categories:
            if terms[i] == category.lower():
                terms[i] = category.lower()[:-1]

    # Eliminar palabras vacías o irrelevantes
    stop_words = ['', 'de','o','en','la','el','los','las','y','a','para','por','con','un','una','unos','unas']
    for i in range(len(terms)-1, -1, -1):
        if terms[i] in stop_words:
            del terms[i]

    # Verificar si hay números
    has_numbers = any(t.isdigit() or t.replace('.', '', 1).isdigit() for t in terms)
    if has_numbers:
        # Si hay números, eliminamos 'kg' para no filtrar de más
        terms = [t for t in terms if t != 'kg']

    return terms

from django.db.models import Q

def filter_search_products(search, categories, queryset):
    # Procesar search
    terms = process_search(search, categories)

    # Inicializamos listas por grupos
    words = []
    brands = []
    materials = []
    numbers = []
    kilos = []

    # Clasificar cada término en su grupo
    for term in terms:
        if term.isdigit():
            numbers.append(term)
        else:
            try:
                float(term)
                numbers.append(term)
            except ValueError:
                if term == 'kg':
                    kilos.append(term)
                elif term in ['domyos','maniak','corength','e-series','kraftboost','tunturi']:
                    brands.append(term)
                elif term in ['inclinado','plano','abierto','cuerda','metal','neutro','unilateral','estrecho','gironda','hierro','goma','metalico']:
                    materials.append(term)
                else:
                    words.append(term)

    final_queryset = queryset

    # Función que irá añadiendo filtros(agrupados con ors) a la queryset
    def make_q_terms(qs, term_list, is_number=False):
        if not term_list:
            return qs

        q_term = Q()

        for i in term_list:
            if is_number:
                valor = " {}kg".format(i)
            else:
                valor = i

            q_term = q_term | Q(name__icontains=valor)

        return qs.filter(q_term)
    
    #Añadimos los filtros a todos los tipos de palabras que podria buscar el usuario
    final_queryset = make_q_terms(final_queryset,words)
    final_queryset = make_q_terms(final_queryset,brands)
    final_queryset = make_q_terms(final_queryset,materials)
    final_queryset = make_q_terms(final_queryset,numbers,is_number=True)
    final_queryset = make_q_terms(final_queryset,kilos)

    return final_queryset