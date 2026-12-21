# Perguntas frequentes

[English](../FAQ.md) | **Português Brasileiro** · [Início](README.md) · [Baixar 1.0](https://github.com/Crisito87/operation-phoenix/releases/download/ptbr-v1.0.0/Operation_Phoenix_PT-BR_1.0.zip)

**Preciso instalar a tradução inglesa primeiro?** Não. Use seu disco japonês intacto para cada edição e salve os resultados em pastas diferentes.

**Qual disco funciona?** A edição japonesa SLPS-01441 em três arquivos BIN e um CUE. Compare as três faixas com a [tabela de hashes](INSTALL.md). O montador não lê CHD, ISO nem um BIN único diretamente. O projeto não distribui o jogo.

**Por que o pacote é tão pequeno?** O programa usa os filmes do seu disco, aplica as legendas localmente e verifica o resultado. O BPS isolado deixa os filmes em japonês. Para obter a edição completa, execute o montador com o disco original.

**O montador recusou o JAR. E agora?** Confira a versão 2.1 beta, revisão 4378, e o SHA-256 de `jpsxdec.jar` no [guia](INSTALL.md). Extraia o arquivo inteiro, inclusive as bibliotecas, e confirme que `java -version` funciona.

**Onde estão as vozes em português?** A tradução é de texto, gráficos e legendas. As vozes, as canções e os efeitos são os originais.

**Por que alguns nomes continuam em japonês?** Quatro nomes de caminhões e dois de motoristas ficaram com a grafia original porque a leitura não pôde ser confirmada. Veja os [limites conhecidos](KNOWN_ISSUES.md).

**Posso usar meu cartão de memória?** O formato foi preservado. Faça uma cópia de segurança, selecione o cartão correto no emulador e carregue pelo menu do jogo. Evite estados instantâneos de outras versões.

**Onde foi testado?** Em DuckStation e PCSX-ReARMed. A montagem foi testada no Linux. Não houve validação em PlayStation físico ou MiSTer. Nem todas as ramificações foram vistas em partidas normais.

**As conquistas funcionam?** O identificador local `49717dec637764f1458491b932cbc439` coincide com o original. O reconhecimento pelo serviço e o desbloqueio de conquistas não foram testados.

**Quem traduziu?** Cris dirigiu o projeto com ampla assistência de IA. O texto japonês foi a fonte principal. Veja os [créditos](CREDITS.md).

**Encontrei um erro.** [Abra um relato em português](https://github.com/Crisito87/operation-phoenix/issues/new?template=erro_pt_br.yml) com a versão e os passos para reproduzir o problema. Não envie o jogo, a BIOS ou gravações.
