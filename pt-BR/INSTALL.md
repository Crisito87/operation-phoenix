# Como instalar a tradução brasileira

[English](../INSTALL.md) | **Português Brasileiro** · [Início](README.md) · [Baixar 1.0](https://github.com/Crisito87/operation-phoenix/releases/download/ptbr-v1.0.0/Operation_Phoenix_PT-BR_1.0.zip)

Escolha o ZIP com montador ou a [aplicação manual com xdelta3](#alternativa-manual-com-xdelta3).

Para usar o montador, baixe [Operation_Phoenix_PT-BR_1.0.zip](https://github.com/Crisito87/operation-phoenix/releases/download/ptbr-v1.0.0/Operation_Phoenix_PT-BR_1.0.zip) na [página da edição brasileira](https://github.com/Crisito87/operation-phoenix/releases/tag/ptbr-v1.0.0). O arquivo tem 940.354 bytes. Confira o SHA-256 antes de extrair.

`4caa5a7bbd0f2560a876e83060e6d2c78de2dd8a9db3afe2dfeab81190a94f86`

## Confira a origem

Use uma cópia própria e sem modificações de **Bakusou Dekotora Densetsu - Otoko Ippiki Yume Kaidou (Japan)**, SLPS-01441 (Japão, NTSC-J), no formato Redump. Identifique a edição exata pelos hashes das três faixas. Comece sempre pelo original japonês, mesmo que já tenha instalado a edição inglesa. O CUE deve listar três arquivos BIN separados, em ordem, com os nomes entre aspas. A primeira faixa contém dados MODE2/2352 e as outras duas contêm áudio. Mantenha os nomes indicados no CUE e os arquivos na mesma pasta. Uma versão já traduzida, um CHD ou um BIN único não serve como entrada direta.

| Faixa | Bytes | SHA-256 do disco japonês |
|---|---:|---|
| 1 | 560900256 | `b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69` |
| 2 | 42846384 | `e99372e6727722fc008c66c3fe2de693a8197d9a7ffb7636b30c3270c778c7ad` |
| 3 | 52148544 | `22375bc58b670e393946a575de2e2164047ac78378e718eeedb6bd061543d369` |

O SHA-1 da faixa 1 japonesa é `5fa36591679dcb1efff4fcfdaaf43d5c0f19f2b2`.

O CUE original começa a faixa 1 em `00:00:00`. As faixas 2 e 3 têm `INDEX 00` em `00:00:00` e `INDEX 01` em `00:03:42` e `00:03:70`, respectivamente.

## Alternativa manual com xdelta3

Baixe [`Operation_Phoenix_PTBR_1.0_Track01.xdelta`](https://github.com/Crisito87/operation-phoenix/releases/download/ptbr-v1.0.0/Operation_Phoenix_PTBR_1.0_Track01.xdelta) (27.167.229 bytes). Confira o SHA-256 do patch:

`8ae416a4df9b46ee6f335ebfcbcf78a6fe1a67d48505b62394d818aef8e91bef`

1. Confira o SHA-256 da **Faixa 1 japonesa** na tabela acima. Separe uma nova pasta para o jogo traduzido. Copie o CUE original e os BINs das faixas 2 e 3 para ela.
2. Com o `xdelta3` disponível no terminal, aplique o patch diretamente à Faixa 1 japonesa. Ajuste os caminhos para os arquivos no seu computador. Grave o resultado em um arquivo novo.

   ```sh
   xdelta3 -d -s "Bakusou Dekotora Densetsu - Otoko Ippiki Yume Kaidou (Japan) (Track 1).bin" "Operation_Phoenix_PTBR_1.0_Track01.xdelta" "PT-BR/Operation Phoenix PT-BR 1.0 (Track 1).bin"
   ```

3. No CUE copiado, altere somente o nome entre aspas no primeiro `FILE` para `Operation Phoenix PT-BR 1.0 (Track 1).bin`. Conserve os nomes das faixas 2 e 3 e todos os índices e tipos de faixa do CUE.
4. Confira os SHA-256 dos BINs na seção [Confira o resultado](#confira-o-resultado) e abra o CUE copiado.

O xdelta produz a mesma Faixa 1 da versão 1.0, com as legendas da abertura e do encerramento já incluídas. Este método usa apenas o xdelta3. As faixas de áudio são as do disco japonês.

## Instalação com o ZIP

## Prepare as ferramentas

- Descompacte o pacote inteiro. Reserve pelo menos 3 GiB livres no destino.
- Instale Python 3.10 ou posterior com pip e Java 8 ou posterior. Verifique se `java -version` funciona. A montagem foi testada no Linux com Python 3.10 e OpenJDK 11.
- Obtenha [jPSXdec 2.1 beta, revisão 4378](https://github.com/m35/jpsxdec/releases) de Michael Sabin. Extraia `jpsxdec_v2.1-beta.zip` e mantenha as bibliotecas ao lado do JAR. O SHA-256 de `jpsxdec.jar` deve ser `a7f3202f0982eb953fcd3c7eaa6ce28754ab929237f4e2bba49d163f3491c6a2`.

## Execute o montador

Abra o terminal na pasta que contém este guia e o diretório `builder`. No Linux ou macOS, use os comandos abaixo.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r builder/requirements.txt
.venv/bin/python builder/phoenix_build.py
```

No PowerShell do Windows, use os comandos equivalentes.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r builder\requirements.txt
.\.venv\Scripts\python.exe builder\phoenix_build.py
```

Quando solicitado, informe o caminho do CUE japonês, o caminho de `jpsxdec.jar` e o nome de uma **nova pasta** dentro de um diretório existente. A montagem leva alguns minutos. O programa verifica as três faixas, aplica o BPS à faixa 1 e recria as legendas de abertura e encerramento a partir dos seus arquivos. O montador brasileiro exige os BINs japoneses intactos. O BPS básico sozinho deixa os filmes sem legendas em português.

Para automação, o programa também aceita `--cue "origem.cue" --jpsxdec "jpsxdec.jar" --out "Jogo PT-BR"`. O SHA-256 do BPS básico é `af039285df601a120a7d49cf9335ef6c03ab111f6ef520495de7e39012ee0711`.

## Confira o resultado

Com o ZIP, aguarde a mensagem de verificação concluída e abra **Bakusou Dekotora - Operation Phoenix PT-BR 1.0.cue**. Com o xdelta, abra a cópia do CUE ajustada na instalação manual. Mantenha as três faixas junto do CUE. As duas faixas de áudio são idênticas às originais.

| Arquivo | Bytes | SHA-256 da edição brasileira |
|---|---:|---|
| Faixa 1 | 561427104 | `1f7110b4b7a87d468fbd465091557ff27c377a832f0029302519ca921f38de6f` |
| Faixa 2 | 42846384 | `e99372e6727722fc008c66c3fe2de693a8197d9a7ffb7636b30c3270c778c7ad` |
| Faixa 3 | 52148544 | `22375bc58b670e393946a575de2e2164047ac78378e718eeedb6bd061543d369` |
| CUE gerado | 391 | `4cee0dff3092b50890bebb394915ed9f3d8135a62541b02be4815c8ce43adaf4` |

No Linux, confira com `sha256sum *.bin`. No PowerShell, use `Get-FileHash *.bin -Algorithm SHA256`. Em caso de falha, confira a origem e o espaço livre e tente de novo em outra pasta. Se usou o montador, confira também o JAR e consulte `montagem.log`, se disponível. O log pode conter caminhos pessoais.

Inicie o jogo do zero. Use o menu do próprio jogo para carregar uma gravação do cartão. Estados instantâneos do emulador podem conservar dados antigos.


O procedimento foi testado no Linux. Os comandos para Windows e macOS ainda precisam de confirmação nessas plataformas. Veja as [perguntas frequentes](FAQ.md).
