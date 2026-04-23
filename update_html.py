import re

with open(r"c:\Users\brand\Desktop\Nueva carpeta (2)\examen-filtro-2026\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# HTML tags
content = content.replace("<html>", '<html lang="es">')
content = content.replace("<head>", "<head>\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">")
content = content.replace('<div class="header">', '<header class="header">')
content = content.replace('</div>\n\n  <!-- Error: div en lugar de main -->', '</header>\n\n  <!-- Error: div en lugar de main -->')

content = content.replace('<div class="nav">', '<nav class="nav">')
content = content.replace('      </div>\n    </div>', '      </ul>\n    </nav>')

content = content.replace('<div class="nav-links">', '<ul class="nav-links">')
content = re.sub(r'<a href="([^"]+)">([^<]+)</a>', r'<li><a href="\1">\2</a></li>', content)

content = content.replace('<div class="main">', '<main class="main">')
content = content.replace('</div><!-- /main -->', '</main><!-- /main -->')

content = content.replace('<div class="hero" id="personaje">', '<section class="hero" id="personaje">')
content = content.replace('      </div>\n    </div>\n\n    <!-- Error: div en lugar de section -->\n    <div class="stats-section"', '      </div>\n    </section>\n\n    <!-- Error: div en lugar de section -->\n    <section class="stats-section"')
content = content.replace('<div class="stats-section" id="stats">', '<section class="stats-section" id="stats">')
content = content.replace('      </div>\n    </div>\n\n    <!-- Error: div en lugar de section -->\n    <div class="skills-section"', '      </div>\n    </section>\n\n    <!-- Error: div en lugar de section -->\n    <section class="skills-section"')
content = content.replace('<div class="skills-section" id="habilidades">', '<section class="skills-section" id="habilidades">')
content = content.replace('      </div>\n\n    </div>\n\n    <!-- Error: div en lugar de section -->\n    <div class="challenge-section"', '      </div>\n\n    </section>\n\n    <!-- Error: div en lugar de section -->\n    <section class="challenge-section"')
content = content.replace('<div class="challenge-section" id="desafio">', '<section class="challenge-section" id="desafio">')
content = content.replace('      </form>\n    </div>\n\n  </div><!-- /main -->', '      </form>\n    </section>\n\n  </main><!-- /main -->')

content = content.replace('<div class="footer">', '<footer class="footer">')
content = content.replace('  </div>\n\n  <!-- El alumno', '  </footer>\n\n  <!-- El alumno')

# Hero details
content = content.replace('<div class="hero-title"', '<h1 class="hero-title"')
content = content.replace('Zara Darkbane</div>', 'Zara Darkbane</h1>')

content = content.replace('<div class="hero-bio"', '<p class="hero-bio"')
content = content.replace('desafiarla.\n        </div>', 'desafiarla.\n        </p>')

content = content.replace('<div class="hero-meta"', '<dl class="hero-meta"')
content = content.replace('</dl>\n      </div>\n    </section>', '</dl>\n      </div>\n    </section>') # Handled differently

# Hero meta DL structure
content = content.replace('<div style="margin-bottom: 6px;"><span style="color: #e94560;">Nivel:</span> 7</div>',
                          '<div style="margin-bottom: 6px;"><dt style="color: #e94560; display: inline-block;">Nivel:</dt> <dd style="display: inline-block; margin: 0;">7</dd></div>')
content = content.replace('<div style="margin-bottom: 6px;"><span style="color: #e94560;">Alineación:</span> Neutral Maligna</div>',
                          '<div style="margin-bottom: 6px;"><dt style="color: #e94560; display: inline-block;">Alineación:</dt> <dd style="display: inline-block; margin: 0;">Neutral Maligna</dd></div>')
content = content.replace('<div><span style="color: #e94560;">Origen:</span> Torre de los Arcanos</div>',
                          '<div><dt style="color: #e94560; display: inline-block;">Origen:</dt> <dd style="display: inline-block; margin: 0;">Torre de los Arcanos</dd></div>')
content = content.replace('        </div>\n      </div>\n    </section>', '        </dl>\n      </div>\n    </section>')

# Stats
content = content.replace('<div class="section-title">Stats de Combate</div>', '<h2 class="section-title">Stats de Combate</h2>')
content = content.replace('<div class="stat-card">', '<article class="stat-card">')
content = content.replace('        </div>\n\n        <article class="stat-card">', '        </article>\n\n        <article class="stat-card">')
content = content.replace('        </div>\n\n      </div>\n    </section>', '        </article>\n\n      </div>\n    </section>')

# Skills
content = content.replace('<div class="section-title">Habilidades</div>', '<h2 class="section-title">Habilidades</h2>')
content = content.replace('<div class="skill-card">', '<article class="skill-card">')
content = content.replace('        </div>\n      </div>\n\n      <article class="skill-card">', '        </div>\n      </article>\n\n      <article class="skill-card">')
content = content.replace('        </div>\n      </div>\n\n    </section>', '        </div>\n      </article>\n\n    </section>')
content = content.replace('<div class="skill-name"', '<h3 class="skill-name"')
content = content.replace('</div>\n        <div class="skill-desc">', '</h3>\n        <p class="skill-desc">')
content = content.replace('        <div class="skill-desc">\n          Lanza una esfera de fuego puro que explota al impacto, causando daño en área.\n        </div>', '        <p class="skill-desc">\n          Lanza una esfera de fuego puro que explota al impacto, causando daño en área.\n        </p>')
content = content.replace('        <div class="skill-desc">\n          Crea una barrera de cristal helado que absorbe el siguiente golpe recibido.\n        </div>', '        <p class="skill-desc">\n          Crea una barrera de cristal helado que absorbe el siguiente golpe recibido.\n        </p>')
content = content.replace('        <div class="skill-desc">\n          Canaliza energía arcana oscura y dispara un rayo que atraviesa cualquier escudo.\n          Aturde al objetivo durante 2 turnos.\n        </div>', '        <p class="skill-desc">\n          Canaliza energía arcana oscura y dispara un rayo que atraviesa cualquier escudo.\n          Aturde al objetivo durante 2 turnos.\n        </p>')


# Challenge
content = content.replace('<div class="section-title">¿Te animás a desafiarla?</div>', '<h2 class="section-title">¿Te animás a desafiarla?</h2>')
content = content.replace('<div class="challenge-intro"', '<p class="challenge-intro"')
content = content.replace('atreven.\n      </div>', 'atreven.\n      </p>')

# Inputs
content = content.replace('<input type="text" id="challenger-name" placeholder="Nombre de tu personaje">', '<label for="challenger-name">Nombre de tu personaje</label>\n        <input type="text" id="challenger-name" placeholder="Nombre de tu personaje">')
content = content.replace('<input type="text" id="challenger-class" placeholder="Clase (Guerrero, Arquero, Paladin...)">', '<label for="challenger-class">Clase</label>\n        <input type="text" id="challenger-class" placeholder="Clase (Guerrero, Arquero, Paladin...)">')
content = content.replace('<select id="challenger-level">', '<label for="challenger-level">Nivel</label>\n        <select id="challenger-level">')

# Button
content = content.replace('<div class="btn" id="submit-btn">Inscribirme al torneo</div>', '<button type="submit" class="btn" id="submit-btn">Inscribirme al torneo</button>')

# Footer
content = content.replace('<div>© 2025 Chronicles of Code — Todos los derechos reservados</div>', '<p>© 2025 Chronicles of Code — Todos los derechos reservados</p>')
content = content.replace('<div>Zara Darkbane no se hace responsable por los daños causados en combate.</div>', '<p>Zara Darkbane no se hace responsable por los daños causados en combate.</p>')

# Images
content = content.replace('<img src="https://picsum.photos/seed/zara/120/120" class="avatar">', '<img src="https://picsum.photos/seed/zara/120/120" class="avatar" alt="Avatar de Zara Darkbane">')
content = content.replace('<img src="https://picsum.photos/seed/heart/40/40" style="width: 40px; border-radius: 50%;">', '<img src="https://picsum.photos/seed/heart/40/40" style="width: 40px; border-radius: 50%;" alt="Icono de Vida">')
content = content.replace('<img src="https://picsum.photos/seed/mana/40/40" style="width: 40px; border-radius: 50%;">', '<img src="https://picsum.photos/seed/mana/40/40" style="width: 40px; border-radius: 50%;" alt="Icono de Mana">')
content = content.replace('<img src="https://picsum.photos/seed/sword/40/40" style="width: 40px; border-radius: 50%;">', '<img src="https://picsum.photos/seed/sword/40/40" style="width: 40px; border-radius: 50%;" alt="Icono de Ataque">')
content = content.replace('<img src="https://picsum.photos/seed/shield/40/40" style="width: 40px; border-radius: 50%;">', '<img src="https://picsum.photos/seed/shield/40/40" style="width: 40px; border-radius: 50%;" alt="Icono de Defensa">')

# CSS fixes
css_replace = """
    body {
      font-family: Georgia, serif;
      margin: 0;
      /* Error: bajo contraste — texto gris claro sobre fondo casi blanco */
      color: #e0e0e0;
      background: #121212;
    }

    .header {
      background: #1a1a2e;
      padding: 16px 40px;
      border-bottom: 3px solid #e94560;
    }

    .nav {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .logo {
      color: #e94560;
      font-size: 1.4rem;
      font-weight: bold;
    }

    /* Error: sin flexbox, navegación con display inline-block */
    .nav-links {
      display: flex;
      gap: 20px;
      list-style: none;
      margin: 0;
      padding: 0;
    }

    .nav-links a {
      text-decoration: none;
      /* Error: muy bajo contraste sobre fondo oscuro */
      color: #ffffff;
    }
    
    .nav-links a:hover {
      text-decoration: underline;
    }

    .hero {
      padding: 60px 40px;
      background: #16213e;
    }

    .avatar {
      width: 120px;
      height: 120px;
      border-radius: 50%;
      border: 3px solid #e94560;
    }

    .class-badge {
      display: inline-block;
      background: #e94560;
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 0.85rem;
      margin-top: 8px;
      /* Error: texto de badge también con bajo contraste */
      color: #ffffff;
      font-weight: bold;
    }

    .section-title {
      font-size: 1.8rem;
      /* Error: color de encabezado con bajo contraste */
      color: #ffffff;
      margin-bottom: 24px;
      border-bottom: 2px solid #e94560;
      padding-bottom: 8px;
    }

    .stats-section {
      padding: 60px 40px;
      background: #0f3460;
    }

    /* Error: grilla de stats con float en lugar de CSS Grid */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
    }

    .stat-card {
      background: #16213e;
      border: 1px solid #e94560;
      padding: 20px;
      text-align: center;
      border-radius: 8px;
    }

    .stat-value {
      font-size: 2.5rem;
      font-weight: bold;
      color: #e94560;
    }

    .stat-label {
      font-size: 0.85rem;
      text-transform: uppercase;
      letter-spacing: 1px;
      /* Error: bajo contraste */
      color: #e0e0e0;
    }

    .skills-section {
      padding: 60px 40px;
      background: #1a1a2e;
    }

    .skill-card {
      border: 1px solid #e94560;
      border-radius: 8px;
      padding: 16px 20px;
      margin-bottom: 12px;
      background: #16213e;
    }

    .skill-cost {
      font-size: 0.8rem;
      /* Error: bajo contraste */
      color: #e0e0e0;
      margin-top: 4px;
    }

    .tags {
      margin-top: 8px;
    }

    .tag {
      display: inline-block;
      background: #e94560;
      padding: 2px 8px;
      font-size: 0.75rem;
      border-radius: 4px;
      margin-right: 4px;
      color: #fff;
    }

    .challenge-section {
      padding: 60px 40px;
      background: #0f3460;
    }

    label {
      display: block;
      margin-bottom: 6px;
      color: #ffffff;
      font-weight: bold;
    }

    /* Error: campos sin estilos accesibles, sin indicador de foco visible */
    input, select {
      display: block;
      width: 100%;
      max-width: 500px;
      padding: 10px;
      margin-bottom: 14px;
      border: 1px solid #e94560;
      background: #16213e;
      color: #ffffff;
      box-sizing: border-box;
      border-radius: 4px;
    }
    
    input:focus, select:focus, button:focus {
      outline: 2px solid #ffffff;
      outline-offset: 2px;
    }

    /* Error: botón de envío como div, no como button */
    .btn {
      display: inline-block;
      padding: 10px 28px;
      background: #e94560;
      color: #fff;
      cursor: pointer;
      border: none;
      border-radius: 4px;
      font-size: 1rem;
    }
    
    .btn:hover {
      background: #c12942;
    }

    .footer {
      background: #1a1a2e;
      color: #fff;
      text-align: center;
      padding: 20px;
      border-top: 3px solid #e94560;
    }"""

old_css = content[content.find('    body {'):content.find('  </style>')]
content = content.replace(old_css, css_replace + "\n")

with open(r"c:\Users\brand\Desktop\Nueva carpeta (2)\examen-filtro-2026\index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Done")
