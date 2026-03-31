# Desafio MBA Engenharia de Software com IA - Full Cycle

1. **Criar e ativar um ambiente virtual (`venv`):**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```
2. **Instalar as dependências:**

   **Opção A - A partir do `requirements.txt`:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configurar as variáveis de ambiente:**

   - Duplique o arquivo `.env.example` e renomeie para `.env`
   - Abra o arquivo `.env` e substitua os valores pelas suas chaves de API reais obtidas conforme instruções abaixo

4. **Inicie o ambiente local**

   ```bash
   docker compose up
   ```

5. **Execute a Ingestão do documento**
   
   ```bash
   python src/ingest.py
   ```
6. **Execute o Script de Chat

   ```bash
   python src/chat.py
   ```

7. **Exemplo**
   ```bash
   Faça sua pergunta: Qual o faturamento da Empresa SuperTechIABrazil?

   PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
   RESPOSTA: O faturamento da empresa SuperTechIABrazil é de R$ 10.000.000,00.
   ```