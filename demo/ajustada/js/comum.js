// Clínica Exemplo — VERSÃO AJUSTADA — funções usadas por várias páginas.
// Carregado antes do script de cada página (ver demonstracao/gerar.py).
'use strict';

const Claro = {
  /** Só os números de um texto: "123.456.789-09" → "12345678909". */
  digitos: (texto) => texto.replace(/\D/g, ''),

  /** Formata centavos em reais: 17880 → "R$ 178,80". */
  reais: (centavos) => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(centavos / 100),

  /**
   * Mostra (ou apaga) a mensagem de erro de um campo: "Atenção: " + o que aconteceu e como corrigir (O2, O3).
   * Marca o campo com aria-invalid. Devolve true quando não há erro.
   */
  mostrarErro(idDaMensagem, texto, campo) {
    const mensagem = document.getElementById(idDaMensagem);
    mensagem.textContent = texto ? `Atenção: ${texto.charAt(0).toLowerCase()}${texto.slice(1)}` : '';
    if (campo) {
      if (texto) campo.setAttribute('aria-invalid', 'true');
      else campo.removeAttribute('aria-invalid');
    }
    return !texto;
  },

  /** Data por extenso e relativa (perfil Números): "terça-feira, 15 de dezembro (em 12 dias)". */
  prazo(dataIso) {
    const hoje = new Date();
    hoje.setHours(0, 0, 0, 0);
    const [ano, mes, dia] = dataIso.split('-').map(Number);
    const data = new Date(ano, mes - 1, dia);
    const dias = Math.round((data - hoje) / 864e5);
    const extenso = new Intl.DateTimeFormat('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' }).format(data);
    const relativo = new Intl.RelativeTimeFormat('pt-BR', { numeric: 'auto' }).format(dias, 'day');
    return `${extenso} (${relativo})`;
  },

  /** Rascunho guardado neste aparelho, para nada se perder ao recarregar ou parar (A6, R4). */
  rascunho: {
    guardar(chave, dados) { try { localStorage.setItem(chave, JSON.stringify(dados)); } catch (e) { /* navegador sem armazenamento */ } },
    ler(chave) { try { return JSON.parse(localStorage.getItem(chave) || 'null'); } catch (e) { return null; } },
    apagar(chave) { try { localStorage.removeItem(chave); } catch (e) { /* nada a fazer */ } },
  },
};
