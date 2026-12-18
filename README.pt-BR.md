# ARA 1466 — Space Careers Compass

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Encontre sua órbita no setor espacial.

Uma bússola local para carreiras espaciais: avalie suas habilidades (0–5) e ela classifica oito caminhos reais do setor espacial — astrofísica, engenharia aeroespacial, operações de missão, dados espaciais, astrobiologia, sistemas de satélite, comunicação científica e política espacial — com nota de afinidade, as lacunas exatas a fechar e um plano de estudos para a melhor órbita.

![print](assets/print.png)

![gráfico](assets/grafico.svg)

## Como rodar

```sh
make demo
make serve   # http://127.0.0.1:14660
./bin/ara1466 plan exemplo/profile.json
./bin/ara1466 grafico assets/grafico.svg
./bin/ara1466 --version
```

A interface web é completa em inglês (padrão), português e espanhol, com seletor EN/PT/ES visível e preferência salva em `localStorage`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1466","porta":14660}`
- `GET /api/demo` → JSON da demonstração offline determinística
- `POST /api/plan` → mesma análise da CLI, JSON de entrada/saída

## Exemplo

Entrada: `exemplo/profile.json`. Resultado principal da demonstração: `Aerospace Engineering · 100/100`.

## Testes

```sh
make check
```

Os testes cobrem o núcleo, os três idiomas da interface (mesmas chaves i18n em EN/PT/ES), os três READMEs e o gráfico determinístico.

## Privacidade e limites honestos

Local e privado: escuta só em `127.0.0.1:14660`, só biblioteca padrão, zero dependências, sem nuvem, sem telemetria, sem rede externa. É uma ajuda de planejamento, não aconselhamento profissional; confira detalhes do mundo real (carreiras, segurança de crianças, condições de observação, locais) com pessoas qualificadas e fontes oficiais.

## Licença

MIT © 2026 allyxzs
