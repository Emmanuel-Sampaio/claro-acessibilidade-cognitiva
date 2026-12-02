// DEMONSTRAÇÃO CLARO — funções comuns da versão ajustada.

// Marca no menu a página atual (orientação: onde estou)
(function () {
  const atual = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.menu a').forEach((a) => {
    if (a.getAttribute('href') === atual) a.setAttribute('aria-current', 'page');
  });
})();

// Rascunho guardado neste aparelho: nada se perde ao recarregar ou parar
function claroRascunho(form, chave) {
  function salvar(extra) {
    const d = Object.assign({}, extra || {});
    for (const c of form.elements) {
      if (!c.name || c.type === 'password') continue;
      if (c.type === 'radio') { if (c.checked) d[c.name] = c.value; } else d[c.name] = c.value;
    }
    try { localStorage.setItem(chave, JSON.stringify(d)); } catch (e) {}
  }
  function restaurar() {
    let d = null;
    try { d = JSON.parse(localStorage.getItem(chave) || 'null'); } catch (e) {}
    if (!d) return null;
    for (const c of form.elements) {
      if (!c.name || !(c.name in d)) continue;
      if (c.type === 'radio') c.checked = (c.value === d[c.name]); else c.value = d[c.name];
    }
    return d;
  }
  function limpar() { try { localStorage.removeItem(chave); } catch (e) {} }
  return { salvar, restaurar, limpar };
}

// Mensagem de erro: "Atenção:" + o que aconteceu + como corrigir, ligada ao campo
function claroErro(idMensagem, texto, campo) {
  const el = document.getElementById(idMensagem);
  el.textContent = texto ? 'Atenção: ' + texto.charAt(0).toLowerCase() + texto.slice(1) : '';
  if (campo) { if (texto) campo.setAttribute('aria-invalid', 'true'); else campo.removeAttribute('aria-invalid'); }
  return !texto;
}

const claroDigitos = (t) => t.replace(/\D/g, '');
const claroReal = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });

// Data por extenso + relativa: "terça-feira, 15 de dezembro (em 13 dias)"
function claroPrazo(iso) {
  const hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  const [a, m, d] = iso.split('-').map(Number);
  const dia = new Date(a, m - 1, d);
  const dias = Math.round((dia - hoje) / 864e5);
  const ext = new Intl.DateTimeFormat('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' }).format(dia);
  const rel = new Intl.RelativeTimeFormat('pt-BR', { numeric: 'auto' }).format(dias, 'day');
  return `${ext} (${rel})`;
}
