document.addEventListener('DOMContentLoaded', () => {
  const challengeForm = document.getElementById('challenge-form');

  challengeForm.addEventListener('submit', (event) => {
    event.preventDefault(); // Evitamos que la página se recargue

    // Declaración de las estadísticas del personaje conectadas al formulario
    // Usamos 'const' para valores que obtenemos del DOM (no reasignables directamente en su tipo primitivo en esta ejecución)
    const name = document.getElementById('challenger-name').value;
    const characterClass = document.getElementById('challenger-class').value;
    const levelInput = document.getElementById('challenger-level').value;
    
    // Validamos que se haya seleccionado un nivel
    const level = levelInput ? parseInt(levelInput, 10) : 1;

    // Declaración de las estadísticas secundarias usando 'let' por si cambian durante el "combate" o "juego"
    let health = 100 + (level * 10);
    let mana = 50 + (level * 5);
    let attack = 15 + (level * 2);
    let defense = 10 + (level * 2);

    // Opcional: Agruparlas en un objeto para mejor manejo
    const challengerStats = {
      name: name,
      characterClass: characterClass,
      level: level,
      health: health,
      mana: mana,
      attack: attack,
      defense: defense
    };

    console.log("¡Nuevo retador registrado!", challengerStats);
    alert(`¡Personaje ${name} (${characterClass} Nivel ${level}) ha sido registrado para desafiar a Zara!`);
    
    // Reseteamos el formulario
    challengeForm.reset();
  });
});

// Función declarada para calcular el daño
function calculateDamage(attack, defense) {
  const damage = attack - defense;
  return damage > 0 ? damage : 0;
}

// Arrow function para verificar si el personaje está vivo
const isAlive = (health) => health > 0;

// Arrow function para verificar si se puede lanzar un hechizo
const canCastSpell = (currentMana, spellCost, isStunned) => currentMana >= spellCost && !isStunned;

// Función declarada para obtener la presentación del personaje
function getPresentation(name, characterClass, level) {
  return `${name} — ${characterClass} (Nivel ${level})`;
}
