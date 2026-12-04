"""Landing pages for the Featured AI Consultants. Run from webapp/site/emeworld.
URLs name the specialty, not the company. Facts come from each company's own website.
sales = the sales person's eName; leave None until the owner gives it (never invent one)."""
import html
import json
from urllib.parse import quote

CONSULTANTS = [
    dict(slug='ai-native-operations', company='GenAI Labs', sales='eDiego', person='Diego',
         logo='genailabs.png', logow=48, wordmark=True,
         site='https://genailabs.tech/', contact='https://genailabs.tech/contact',
         eyebrow='AI native operations', h1='Make your operations AI native',
         lead='GenAI Labs helps mid size organizations go AI native, putting AI agents to work on real processes with people kept in the loop.',
         title='AI native operations and AI agents for mid size organizations | EME World',
         about='GenAI Labs is a hands on team that brings your company knowledge into one place and deploys AI agents step by step, starting with the work that matters most. You keep ownership of your data and stay free to choose your AI model.',
         services=[('Discovery and process mapping', 'Maps your processes, data and costs, and projects the return before building.'),
                   ('Company brain', 'Brings your sources together into living knowledge that is ready for AI.'),
                   ('Multi agent system', 'Deploys AI agents one step at a time, beginning with the highest impact uses.'),
                   ('Agentic training', 'Trains and evaluates your staff with an AI training agent.'),
                   ('Progressive autonomy', 'Agents start supervised and earn independence as their results are proven.')],
         prompts=['What does going AI native involve?', 'Where would we start?', 'Who owns our data?']),
    dict(slug='tech-talent-training', company='Level Up', sales='eLouis', person='Louis',
         logo='levelup.png', logow=199, wordmark=False,
         site='https://levelup.gt/', contact='https://levelup.gt/contacto/',
         eyebrow='Technology talent and training', h1='Grow your technology talent',
         lead='Level Up prepares people in Central America for the challenges of work and business, and connects companies with technology talent.',
         title='Technology talent, training and recruitment in Guatemala | EME World',
         about='Based in Guatemala City, Level Up helps students and companies build new skills. Its programs work on critical thinking, self learning, decision making, civic values and teamwork alongside technology.',
         services=[('Recruitment', 'Connects companies with technology candidates its team has taught and evaluated.'),
                   ('Courses and certification', 'Intensive, practical programs in technology and innovation.'),
                   ('Bootcamps', 'Focused programs to build new skills.'),
                   ('Projects', 'Solutions designed for the technology, education and social goals of your organization.'),
                   ('Sponsorship', 'Fund scholarships and training programs for others.')],
         prompts=['Can you help us hire?', 'What courses do you offer?', 'How can we sponsor training?']),
    dict(slug='drupal-content-technology', company='TrazerEdge', sales='eTracy', person='Tracy',
         logo='trazeredge.png', logow=264, wordmark=False,
         site='https://www.trazeredge.com/', contact='https://www.trazeredge.com/contact',
         eyebrow='Drupal and content technology', h1='Create, manage and deliver your content',
         lead='TrazerEdge helps organizations build digital experiences for web, print and mobile, with Drupal consulting at its core.',
         title='Drupal consulting, digital asset management and content technology | EME World',
         about='TrazerEdge is a content technology consultancy in Westfield, New Jersey. Its management team brings decades of experience, and the company fits custom solutions into the technology you already have.',
         services=[('Drupal consulting', 'Enterprise Drupal sites and applications.'),
                   ('Digital asset management', 'EnterMedia to track, manage and share photos, videos and documents.'),
                   ('Publishing workflows', 'vjoon K4 and vjoon seven for Adobe InDesign and InCopy teams.'),
                   ('Records and documents', 'OpenKM to store and track physical and digital records.'),
                   ('Custom development', 'Solutions built into your existing technology.')],
         prompts=['Can you help with our Drupal site?', 'How do we organize our media files?', 'Do you build custom integrations?']),
]

E = html.escape

for c in CONSULTANTS:
    name = c['sales'] or f"{c['company']} assistant"
    if c['sales']:
        welcome = f"Hi, I'm {name}, {c['person']}'s Electronic Me on the sales team at {c['company']}. What would you like to improve?"
    else:
        welcome = f"Hi, I'm the sales assistant for {c['company']}. What would you like to improve?"
    persona = dict(name=name, company=c['company'], welcome=welcome, contact=c['contact'], open=True)
    mark = f'<b>{E(c["company"])}</b>' if c['wordmark'] else ''
    rows = ''.join(f'        <div><h3>{E(h)}</h3><p>{E(p)}</p></div>\n' for h, p in c['services'])
    ask = f"Talk to {c['sales']}" if c['sales'] else 'Chat with sales'
    page = f'''<main data-chat-persona="{E(json.dumps(persona))}" data-chat-prompts="{E(json.dumps(c['prompts']))}">

  <section class="sb-hero cl-hero" aria-labelledby="cl-title">
    <div class="wrap">
      <p class="cl-logo"><img src="./overview/agencies/{c['logo']}?v=1" alt="{'' if c['wordmark'] else E(c['company'])}" width="{c['logow']}" height="48">{mark}<a class="cl-site" href="{c['site']}" rel="noopener">{c['site'].split('//')[1].strip('/').replace('www.', '')}</a></p>
      <span class="eyebrow">{E(c['eyebrow'])}</span>
      <h1 id="cl-title">{E(c['h1'])}</h1>
      <p class="lead">{E(c['lead'])}</p>
      <div class="sb-actions">
        <a class="btn" href="#chat" data-chat-open>{E(ask)}</a>
        <a class="btn ghost" href="./costs.html?agency={quote(c['company'])}&amp;logo={quote(c['logo'])}" rel="nofollow">Estimate your project</a>
      </div>
    </div>
  </section>

  <section class="band soft" aria-labelledby="cl-about">
    <div class="wrap">
      <h2 id="cl-about">About {E(c['company'])}</h2>
      <p class="lead narrow">{E(c['about'])}</p>
      <div class="ag-why">
{rows}      </div>
      <p class="more-link"><a href="{c['contact']}" rel="noopener">Contact {E(c['company'])}</a></p>
    </div>
  </section>

</main>
'''
    xconf = f'''<?xml version="1.0" encoding="UTF-8"?>

<page>
  <layout>/${{applicationid}}/theme/layouts/sitepage.html</layout>
  <inner-layout />
  <property name="pagetitle">{E(c['title'])}</property>
  <property name="metadescription">{E(c['lead'])}</property>
  <property name="canonical">https://eme.world/{c['slug']}.html</property>
  <property name="extracss">products.css</property>
</page>
'''
    open(f"{c['slug']}.html", 'w').write(page)
    open(f"{c['slug']}.xconf", 'w').write(xconf)
    print(c['slug'])
