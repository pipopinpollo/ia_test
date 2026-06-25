const groupsGrid = document.querySelector("#groupsGrid");
const simulateBtn = document.querySelector("#simulateBtn");
const refreshBtn = document.querySelector("#refreshBtn");
const bracketBoard = document.querySelector("#bracketBoard");
const standingsPanel = document.querySelector("#standingsPanel");
const championPanel = document.querySelector("#championPanel strong");

async function request(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || "Error de API");
  }
  return response.json();
}

function groupBy(items, key) {
  return items.reduce((acc, item) => {
    const value = item[key];
    acc[value] = acc[value] || [];
    acc[value].push(item);
    return acc;
  }, {});
}

function renderTeams(teams) {
  const groups = groupBy(teams, "group");
  groupsGrid.innerHTML = Object.keys(groups)
    .sort()
    .map((group) => {
      const rows = groups[group]
        .sort((a, b) => a.ranking - b.ranking)
        .map(
          (team) => `
            <div class="team-row">
              <span class="rank">#${team.ranking}</span>
              <strong>${team.name}</strong>
              <span class="code">${team.country_code}</span>
            </div>
          `,
        )
        .join("");
      return `
        <article class="group-card">
          <header>
            <strong>Grupo ${group}</strong>
            <span>${groups[group].length} equipos</span>
          </header>
          ${rows}
        </article>
      `;
    })
    .join("");
}

function renderMatch(match) {
  const homeWinner = match.winner.id === match.home.id;
  const awayWinner = match.winner.id === match.away.id;
  return `
    <article class="match-card">
      <div class="match-line ${homeWinner ? "winner" : ""}">
        <span>${match.home.name}</span>
        <span class="score">${match.home_goals}</span>
      </div>
      <div class="match-line ${awayWinner ? "winner" : ""}">
        <span>${match.away.name}</span>
        <span class="score">${match.away_goals}</span>
      </div>
      ${match.decided_by_penalties ? '<div class="penalties">Definido por penales</div>' : ""}
    </article>
  `;
}

function renderBracket(result) {
  const columns = [
    ["Octavos", result.round_of_16],
    ["Cuartos", result.quarter_finals],
    ["Semifinales", result.semi_finals],
    ["Final", [result.final]],
  ];
  bracketBoard.classList.remove("empty-state");
  bracketBoard.innerHTML = columns
    .map(
      ([title, matches]) => `
        <div class="bracket-column">
          <h3>${title}</h3>
          ${matches.map(renderMatch).join("")}
        </div>
      `,
    )
    .join("");
}

function renderStandings(groups) {
  standingsPanel.classList.remove("empty-state");
  standingsPanel.innerHTML = groups
    .map((group) => {
      const rows = group.standings
        .map(
          (row) => `
            <div class="standing-row">
              <strong>${row.team.name}</strong>
              <span>${row.points}</span>
              <span>${row.goal_difference}</span>
              <span>${row.goals_for}</span>
            </div>
          `,
        )
        .join("");
      return `
        <article class="standing-card">
          <h3>Grupo ${group.group}</h3>
          <div class="standing-row head">
            <span>Equipo</span><span>Pts</span><span>DG</span><span>GF</span>
          </div>
          ${rows}
        </article>
      `;
    })
    .join("");
}

async function loadTeams() {
  const teams = await request("/teams");
  if (teams.length === 0) {
    const result = await request("/simulator/run", { method: "POST" });
    renderTeams(result.groups.flatMap((group) => group.standings.map((standing) => standing.team)));
    renderBracket(result);
    renderStandings(result.groups);
    championPanel.textContent = result.champion.name;
    return;
  }
  renderTeams(teams);
}

async function simulateTournament() {
  simulateBtn.disabled = true;
  simulateBtn.textContent = "Simulando...";
  try {
    const result = await request("/simulator/run", { method: "POST" });
    renderTeams(result.groups.flatMap((group) => group.standings.map((standing) => standing.team)));
    renderBracket(result);
    renderStandings(result.groups);
    championPanel.textContent = result.champion.name;
  } finally {
    simulateBtn.disabled = false;
    simulateBtn.textContent = "Simular Mundial";
  }
}

simulateBtn.addEventListener("click", simulateTournament);
refreshBtn.addEventListener("click", loadTeams);
loadTeams().catch((error) => {
  groupsGrid.innerHTML = `<div class="empty-state">No se pudo cargar la aplicacion: ${error.message}</div>`;
});
