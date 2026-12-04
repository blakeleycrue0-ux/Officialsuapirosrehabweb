#!/usr/bin/env python3
"""Genera la web en inglés (index.html) y español (es/index.html) desde un único contenido."""
import os

TUBES = '''<svg class="tubes" viewBox="0 -70 1200 500" preserveAspectRatio="xMaxYMid slice" role="img" aria-label="{aria}">
      <defs>
        <linearGradient id="gA" x1="0" x2="1"><stop offset="0" stop-color="#5fd6cf"/><stop offset="1" stop-color="#e9d77a"/></linearGradient>
        <linearGradient id="gB" x1="0" x2="1"><stop offset="0" stop-color="#7a86f2"/><stop offset="1" stop-color="#c9a0f2"/></linearGradient>
        <linearGradient id="gC" x1="0" x2="1"><stop offset="0" stop-color="#c58cf0"/><stop offset=".5" stop-color="#f2a65a"/><stop offset="1" stop-color="#f2c15e"/></linearGradient>
        <linearGradient id="gD" x1="0" x2="1"><stop offset="0" stop-color="#f06a4a"/><stop offset="1" stop-color="#f2a05a"/></linearGradient>
        <linearGradient id="fade" x1="0" x2="1"><stop offset=".15" stop-color="#000"/><stop offset=".62" stop-color="#fff"/></linearGradient>
        <mask id="sharp"><rect x="-100" y="-100" width="1400" height="600" fill="url(#fade)"/></mask>
        <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
        <filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
        <filter id="glow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="9"/></filter>
      </defs>
      <g class="tube-set" fill="none" stroke-linecap="round" stroke-width="46">
        <g filter="url(#blur)">
          <path stroke="url(#gA)" d="M-80 60 C 180 -30 340 40 430 130 C 480 180 520 200 570 200"/>
          <path stroke="url(#gB)" d="M-80 220 C 100 220 160 20 330 30 C 460 38 500 170 570 200"/>
          <path stroke="url(#gC)" d="M-80 330 C 120 330 300 250 440 222 C 500 210 530 200 570 200"/>
          <path stroke="url(#gD)" d="M-80 400 C 140 400 320 380 440 290 C 490 250 520 210 570 200"/>
        </g>
        <g mask="url(#sharp)">
          <path stroke="url(#gA)" d="M-80 60 C 180 -30 340 40 430 130 C 480 180 520 200 570 200"/>
          <path stroke="url(#gB)" d="M-80 220 C 100 220 160 20 330 30 C 460 38 500 170 570 200"/>
          <path stroke="url(#gC)" d="M-80 330 C 120 330 300 250 440 222 C 500 210 530 200 570 200"/>
          <path stroke="url(#gD)" d="M-80 400 C 140 400 320 380 440 290 C 490 250 520 210 570 200"/>
        </g>
      </g>
      <rect x="450" y="168" width="310" height="64" rx="32" fill="#2a2d2c" stroke="#ffffff" stroke-opacity=".28"/>
      <rect x="450" y="168" width="310" height="64" rx="32" fill="#ffffff" fill-opacity=".1"/>
      <a href="#contact"><text x="605" y="207" text-anchor="middle" class="pt">{pill}</text></a>
      <rect x="780" y="198" width="420" height="4" fill="url(#beam)" opacity=".8"/>
      <circle cx="780" cy="200" r="16" fill="#fff" filter="url(#glow)"/>
      <circle cx="780" cy="200" r="7" fill="#fff"/>
    </svg>'''

ICONS = {
1:'<path d="M5 6h14v9H9l-4 3z"/>',
2:'<rect x="6" y="5" width="12" height="15" rx="2"/><path d="M9 3h6v4H9zM9 12h6M9 16h4"/>',
3:'<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h6M10 16h6"/>',
4:'<path d="M5 20V4h10v16M15 12h5M18 9l3 3-3 3"/>'}

def proc(steps):
    xs=[12.5,37.5,62.5,87.5]; ys=[290,90,290,90]; tops=[80,175,80,175]
    nodes=''.join(f'<b class="hex" style="left:{xs[i]}%;top:{ys[i]}px"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[i+1]}</svg></b>' for i in range(4))
    lis=''.join(f'<li style="left:{xs[i]-8.5}%;top:{tops[i]}px"><span>{i+1}</span><h3>{t}</h3><p>{p}</p></li>' for i,(t,p) in enumerate(steps))
    return f'''<div class="proc">
      <svg class="wave" viewBox="0 0 1000 400" preserveAspectRatio="none" aria-hidden="true"><path d="M0 230 C 70 290 90 292 125 290 C 230 288 270 90 375 90 C 480 90 520 292 625 290 C 730 288 770 90 875 90 C 940 90 970 120 1000 130" vector-effect="non-scaling-stroke"/></svg>
      {nodes}
      <ol>{lis}</ol>
    </div>'''

C = {
'en': dict(
 lang='en', root='', other='es/', other_label='ES', other_name='Español', css='styles.css', js='script.js',
 title='Suspiros Rehab · Addiction treatment in Mallorca · Opening 2027',
 desc='Suspiros Rehab is a residential rehabilitation centre for alcohol and drug addiction in Mallorca, opening in 2027. Individual assessment, a written plan and support for families.',
 nav=[('programmes','Programmes'),('admission','Admission'),('team','Team'),('faq','Questions')], nav_cta='Contact',
 badge_b='Opening 2027', badge_t='Rehabilitation in Mallorca',
 h1='Addiction treatment in Mallorca, with a clear process from the first conversation.',
 lead='A residential rehabilitation centre for alcohol and drug addiction, opening in 2027. Individual assessment, a written plan and support for families.',
 cta1='Register your interest', cta2='How admission works',
 conv_h='Every story is different.<br>The first step is the same.', conv_aria='Four paths that become one: talk to admissions', conv_pill='Talk to admissions',
 treat_h='What we treat',
 treat=[('Alcohol','Treatment for alcohol dependence.'),('Cocaine','Treatment for cocaine addiction.'),('Benzodiazepines','Treatment for dependence on prescribed sedatives.'),('Dual diagnosis','Addiction together with mental health conditions.')],
 treat_note='[PENDING: confirm the exact services with the centre.]',
 prog_h='Programmes', prog_unit='weeks', prog_t='Residential programme', prog_note='The right length is agreed after the assessment.',
 how_h='How we work',
 how=[('12-step programme','One part of a broader pathway, alongside clinical support. Not tied to any religion.'),('Group therapy','Sessions most mornings, in a safe space.'),('One-to-one sessions','Weekly with your key worker.'),('Workshops','Relapse prevention, recovery and emotional wellbeing.'),('Wellbeing','Mindfulness, meditation and yoga.')],
 adm_h='How admission works',
 steps=[('First contact','The person or a family member writes or calls.'),('Assessment','A professional reviews each case.'),('Plan and terms','Plan, length and cost in writing.'),('Arrival','Arrival date and first days.')],
 dual_h='We treat the person <strong>and support the family.</strong>',
 dual=[('The person','Individual assessment, a written plan and weekly one-to-one sessions.'),('The family','Guidance for those close to the person. Visits are arranged with the key worker.')],
 team_h='Clinical team',
 team_p='A multidisciplinary team of nurses, psychiatrists, clinical psychologists, therapists and support staff. Staff are available 24 hours a day.',
 team_note='[PENDING: names, qualifications and registration numbers of the team, and the centre’s health authorisation.]',
 faq_h='Questions',
 faq=[('Is my enquiry confidential?','Yes. What you tell us is not shared with third parties without your consent.'),('Can a family member get in touch?','Yes. We can guide families, although admission requires the person’s consent.'),('When does it open?','In 2027. Leave your details and we will contact you with news.'),('How long is the programme?','4, 8 or 12 weeks, agreed after the assessment.'),('How much does it cost?','It depends on the programme and is given in writing after the assessment. [PENDING: prices.]')],
 con_h='Register your interest', con_p='Tell us briefly about your situation. We will reply as soon as possible.', con_note='[PENDING: phone, email, address and opening hours.]',
 f_name='Name', f_phone='Phone', f_email='Email', f_role='I am contacting as', f_roles=['The person themselves','A family member','Other'], f_lang='Preferred language', f_langs=['English','Español'], f_msg='Message',
 f_priv='I accept the <a href="privacy.html">privacy policy</a>.', f_send='Send enquiry', f_status='Form not connected to a sending service yet.',
 foot1='© Suspiros Rehab · Mallorca · Opening 2027', foot2='In a medical emergency call 112.', legal='Privacy', legal_href='privacy.html',
 priv_h='Privacy policy', priv_p='[PENDING: privacy policy and legal notice to be written with a legal adviser once the company details are confirmed.]', back='Back to home'),
'es': dict(
 lang='es', root='../', other='../', other_label='EN', other_name='English', css='../styles.css', js='../script.js',
 title='Suspiros Rehab · Tratamiento de adicciones en Mallorca · Apertura 2027',
 desc='Suspiros Rehab es un centro residencial de rehabilitación de alcohol y drogas en Mallorca, con apertura en 2027. Evaluación individual, plan por escrito y apoyo a las familias.',
 nav=[('programmes','Programas'),('admission','Admisión'),('team','Equipo'),('faq','Preguntas')], nav_cta='Contactar',
 badge_b='Apertura 2027', badge_t='Rehabilitación en Mallorca',
 h1='Tratamiento de adicciones en Mallorca, con un proceso claro desde la primera conversación.',
 lead='Un centro residencial de rehabilitación de alcohol y drogas, con apertura en 2027. Evaluación individual, plan por escrito y apoyo a las familias.',
 cta1='Registrar mi interés', cta2='Cómo es la admisión',
 conv_h='Cada historia es distinta.<br>El primer paso es el mismo.', conv_aria='Cuatro caminos que se convierten en uno: hablar con admisiones', conv_pill='Hablar con admisiones',
 treat_h='Qué tratamos',
 treat=[('Alcohol','Tratamiento de la dependencia del alcohol.'),('Cocaína','Tratamiento de la adicción a la cocaína.'),('Benzodiacepinas','Tratamiento de la dependencia de sedantes recetados.'),('Patología dual','Adicción junto con trastornos de salud mental.')],
 treat_note='[PENDIENTE: confirmar con el centro los servicios exactos.]',
 prog_h='Programas', prog_unit='semanas', prog_t='Programa residencial', prog_note='La duración adecuada se acuerda tras la evaluación.',
 how_h='Cómo trabajamos',
 how=[('Programa de 12 pasos','Una parte de un itinerario más amplio, junto al apoyo clínico. No está ligado a ninguna religión.'),('Terapia de grupo','Sesiones casi todas las mañanas, en un espacio seguro.'),('Sesiones individuales','Cada semana con tu profesional de referencia.'),('Talleres','Prevención de recaídas, recuperación y bienestar emocional.'),('Bienestar','Mindfulness, meditación y yoga.')],
 adm_h='Cómo es la admisión',
 steps=[('Primer contacto','Escribe o llama la persona o un familiar.'),('Evaluación','Un profesional valora cada caso.'),('Plan y condiciones','Plan, duración y coste por escrito.'),('Llegada','Fecha de llegada y primeros días.')],
 dual_h='Tratamos a la persona <strong>y acompañamos a su familia.</strong>',
 dual=[('La persona','Evaluación individual, plan por escrito y sesiones individuales semanales.'),('La familia','Orientación para quienes están cerca de la persona. Las visitas se organizan con el profesional de referencia.')],
 team_h='Equipo clínico',
 team_p='Un equipo multidisciplinar de enfermeras, psiquiatras, psicólogos clínicos, terapeutas y personal de apoyo. El personal está disponible las 24 horas.',
 team_note='[PENDIENTE: nombres, titulaciones y nº de colegiado del equipo, y la autorización sanitaria del centro.]',
 faq_h='Preguntas',
 faq=[('¿Mi consulta es confidencial?','Sí. Lo que nos cuenta no se comparte con terceros sin su consentimiento.'),('¿Puede contactar un familiar?','Sí. Podemos orientar a las familias, aunque el ingreso requiere el consentimiento de la persona.'),('¿Cuándo abre?','En 2027. Deje sus datos y le avisaremos de las novedades.'),('¿Cuánto dura el programa?','4, 8 o 12 semanas, según se acuerde tras la evaluación.'),('¿Cuánto cuesta?','Depende del programa y se informa por escrito tras la evaluación. [PENDIENTE: precios.]')],
 con_h='Registrar mi interés', con_p='Cuéntenos brevemente su situación. Le responderemos lo antes posible.', con_note='[PENDIENTE: teléfono, email, dirección y horario.]',
 f_name='Nombre', f_phone='Teléfono', f_email='Email', f_role='Contacto como', f_roles=['La propia persona','Un familiar','Otro'], f_lang='Idioma preferido', f_langs=['Español','English'], f_msg='Mensaje',
 f_priv='Acepto la <a href="privacidad.html">política de privacidad</a>.', f_send='Enviar consulta', f_status='Formulario pendiente de conectar a un servicio de envío.',
 foot1='© Suspiros Rehab · Mallorca · Apertura 2027', foot2='En una emergencia médica llame al 112.', legal='Privacidad', legal_href='privacidad.html',
 priv_h='Política de privacidad', priv_p='[PENDIENTE: política de privacidad y aviso legal, a redactar con un asesor jurídico cuando se confirmen los datos de la empresa.]', back='Volver al inicio'),
}

def page(c):
    nav=''.join(f'<a href="#{i}">{t}</a>' for i,t in c['nav'])
    treat=''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a,b in c['treat'])
    how=''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a,b in c['how'])
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in c['faq'])
    prog=''.join(f'<div class="pitem"><span class="n">{n}</span><div><h3>{c["prog_unit"]}</h3><p>{c["prog_t"]}</p></div></div>' for n in (4,8,12))
    roles=''.join(f'<option>{r}</option>' for r in c['f_roles'])
    langs=''.join(f'<option>{r}</option>' for r in c['f_langs'])
    d=c['dual']
    alt_en='' if c['lang']=='es' else ''
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<link rel="alternate" hreflang="en" href="{'./' if c['lang']=='en' else '../'}">
<link rel="alternate" hreflang="es" href="{'es/' if c['lang']=='en' else './'}">
<link rel="stylesheet" href="{c['css']}">
</head>
<body>
<header class="top">
  <a class="brand" href="#home">Suspiros Rehab</a>
  <nav aria-label="Main">{nav}</nav>
  <a class="lang" href="{c['other']}" hreflang="{'es' if c['lang']=='en' else 'en'}" lang="{'es' if c['lang']=='en' else 'en'}" title="{c['other_name']}">{c['other_label']}</a>
  <a class="btn small" href="#contact">{c['nav_cta']}</a>
</header>

<main id="home">
  <section class="hero">
    <svg class="rings" viewBox="0 0 1000 700" aria-hidden="true" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="#fff" stroke-width="1.5"><circle cx="230" cy="420" r="150"/><circle cx="330" cy="330" r="130"/><circle cx="420" cy="350" r="110"/><circle cx="330" cy="420" r="330"/><circle cx="330" cy="420" r="520"/></g></svg>
    <div class="emboss" aria-hidden="true"><i class="bar"></i><span class="fig a"><b></b><i></i></span><span class="fig b"><b></b><i></i></span></div>
    <p class="badge"><b>{c['badge_b']}</b> {c['badge_t']}</p>
    <h1>{c['h1']}</h1>
    <p class="lead">{c['lead']}</p>
    <div class="actions">
      <a class="btn" href="#contact">{c['cta1']}</a>
      <a class="btn ghost" href="#admission">{c['cta2']}</a>
    </div>
  </section>

  <section class="converge" aria-labelledby="conv-t">
    <h2 id="conv-t">{c['conv_h']}</h2>
    {TUBES.format(aria=c['conv_aria'],pill=c['conv_pill'])}
  </section>

  <section id="treatment" class="split">
    <div><h2>{c['treat_h']}</h2>
      <div class="dots" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i class="hot"></i><i></i><i></i></div></div>
    <div>
      <ul class="rows">{treat}</ul>
      <p class="note">{c['treat_note']}</p>
    </div>
  </section>

  <section id="programmes" class="programmes">
    <h2>{c['prog_h']}</h2>
    <div class="prog">{prog}</div>
    <p class="prog-note">{c['prog_note']}</p>
  </section>

  <section class="split" id="approach">
    <h2>{c['how_h']}</h2>
    <ul class="rows">{how}</ul>
  </section>

  <section id="admission" class="split">
    <h2>{c['adm_h']}</h2>
    {proc(c['steps'])}
  </section>

  <section class="dual" aria-labelledby="dual-t">
    <h2 id="dual-t">{c['dual_h']}</h2>
    <div class="circles">
      <div class="c dark"><h3>{d[0][0]}</h3><p>{d[0][1]}</p></div>
      <div class="c light"><h3>{d[1][0]}</h3><p>{d[1][1]}</p></div>
    </div>
  </section>

  <section id="team" class="split quiet">
    <h2>{c['team_h']}</h2>
    <div>
      <p>{c['team_p']}</p>
      <p class="note">{c['team_note']}</p>
    </div>
  </section>

  <section id="faq" class="split">
    <h2>{c['faq_h']}</h2>
    <div class="faq">{faq}</div>
  </section>

  <section id="contact" class="contact">
    <div>
      <h2>{c['con_h']}</h2>
      <p>{c['con_p']}</p>
      <p class="note">{c['con_note']}</p>
    </div>
    <!-- Set the form action to the chosen form service (e.g. Formspree) -->
    <form id="form" action="#" method="post" data-msg="{c['f_status']}">
      <label>{c['f_name']}<input name="name" required autocomplete="name"></label>
      <label>{c['f_phone']}<input name="phone" type="tel" required autocomplete="tel"></label>
      <label>{c['f_email']}<input name="email" type="email" autocomplete="email"></label>
      <label>{c['f_role']}<select name="role">{roles}</select></label>
      <label>{c['f_lang']}<select name="language">{langs}</select></label>
      <label>{c['f_msg']}<textarea name="message" rows="4"></textarea></label>
      <label class="check"><input type="checkbox" required> <span>{c['f_priv']}</span></label>
      <button class="btn" type="submit">{c['f_send']}</button>
      <p id="status" role="status"></p>
    </form>
  </section>
</main>

<footer class="foot">
  <span>{c['foot1']}</span>
  <a href="{c['legal_href']}">{c['legal']}</a>
  <span>{c['foot2']}</span>
</footer>
<script src="{c['js']}"></script>
</body>
</html>
'''

def stub(c):
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['priv_h']} · Suspiros Rehab</title><meta name="robots" content="noindex"><link rel="stylesheet" href="{c['css']}"></head>
<body><main style="max-width:760px;margin:0 auto;padding-top:48px"><section>
<h1 style="font-size:2.2rem">{c['priv_h']}</h1><p class="note">{c['priv_p']}</p><p><a href="index.html">{c['back']}</a></p>
</section></main></body></html>
'''

os.makedirs('es',exist_ok=True)
open('index.html','w',encoding='utf8').write(page(C['en']))
open('es/index.html','w',encoding='utf8').write(page(C['es']))
open('privacy.html','w',encoding='utf8').write(stub(C['en']))
open('es/privacidad.html','w',encoding='utf8').write(stub(C['es']))
print('ok')
