// Tabelas que rolam para o lado (no celular): focáveis pelo teclado e com nome, para quem não usa mouse (WCAG 2.1.1).
function claroTabelasRolaveis() {
  document.querySelectorAll('.md-typeset__scrollwrap').forEach((w) => {
    const rola = w.scrollWidth > w.clientWidth + 1;
    if (rola && !w.hasAttribute('tabindex')) {
      const cab = w.querySelector('th');
      w.setAttribute('tabindex', '0');
      w.setAttribute('role', 'region');
      w.setAttribute('aria-label', 'Tabela' + (cab ? ' começando por ' + cab.textContent.trim() : '') + '; role para o lado para ver tudo');
    } else if (!rola && w.getAttribute('role') === 'region') {
      w.removeAttribute('tabindex'); w.removeAttribute('role'); w.removeAttribute('aria-label');
    }
  });
}
document$.subscribe(() => setTimeout(claroTabelasRolaveis, 0));
window.addEventListener('resize', claroTabelasRolaveis);
