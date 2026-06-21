import json
import argparse
from datetime import date

def generate_nda(seller_name, restaurant_name, buyer_name, city, colombia=False):
    if not seller_name or not restaurant_name or not city:
        return {"error": "Missing required inputs: seller_name, restaurant_name, and city are required."}

    today = date.today().strftime("%B %d, %Y")
    governing_law = f"the Republic of Colombia, with jurisdiction in the courts of the City of {city}" if colombia else f"the jurisdiction of the courts of {city}"
    buyer_placeholder = buyer_name if buyer_name else "[Prospective Buyer Full Legal Name]"

    nda_en = f"""
# MUTUAL NON-DISCLOSURE AGREEMENT

**Date:** {today}

**Between:**
- **Disclosing Party (Seller):** {seller_name}
- **Receiving Party (Buyer):** {buyer_placeholder}
- **Subject Business:** {restaurant_name} (the "Business")

---

## 1. Purpose
The parties wish to explore a potential acquisition transaction involving the Business (the "Transaction"). In connection with this exploration, each party may disclose certain confidential and proprietary information to the other.

## 2. Definition of Confidential Information
"Confidential Information" means any information disclosed by either party to the other, including but not limited to: financial statements, customer lists, recipes, pricing, supplier contracts, lease terms, employee data, and any other business information, whether written, oral, or in any other form.

## 3. Obligations of Receiving Party
The Receiving Party agrees to:
- Hold all Confidential Information in strict confidence.
- Not disclose Confidential Information to any third party without prior written consent from the Disclosing Party.
- Use the Confidential Information solely for the purpose of evaluating the Transaction.
- Limit access to Confidential Information to employees or advisors who have a need to know and are bound by similar obligations.

## 4. Term
This Agreement shall remain in effect for **two (2) years** from the date of execution.

## 5. Exclusions
This Agreement does not apply to information that:
- Was already publicly known at the time of disclosure.
- Becomes publicly known through no fault of the Receiving Party.
- Was independently developed by the Receiving Party without use of Confidential Information.

## 6. Return of Information
Upon request or termination of discussions, the Receiving Party shall promptly return or destroy all Confidential Information and any copies thereof.

## 7. No License
Nothing in this Agreement grants either party any rights in or to the other party's Confidential Information, except as expressly stated herein.

## 8. Governing Law
This Agreement shall be governed by and construed in accordance with the laws of {governing_law}.

## 9. Entire Agreement
This Agreement constitutes the entire understanding between the parties concerning the subject matter hereof.

---

**DISCLOSING PARTY (SELLER)**

Signature: _______________________________ Date: ___________
Name: {seller_name}


**RECEIVING PARTY (BUYER)**

Signature: _______________________________ Date: ___________
Name: {buyer_placeholder}
"""

    nda_es = f"""
---

# ACUERDO MUTUO DE CONFIDENCIALIDAD (NDA)

**Fecha:** {today}

**Entre:**
- **Parte Reveladora (Vendedor):** {seller_name}
- **Parte Receptora (Comprador):** {buyer_placeholder}
- **Negocio Objeto:** {restaurant_name} (el "Negocio")

---

## 1. Propósito
Las partes desean explorar una posible transacción de adquisición del Negocio. En conexión con esta exploración, cada parte podrá revelar información confidencial y propietaria a la otra.

## 2. Definición de Información Confidencial
"Información Confidencial" significa cualquier información revelada por cualquiera de las partes, incluyendo, entre otras: estados financieros, listas de clientes, recetas, precios, contratos con proveedores, términos del arrendamiento, datos de empleados y cualquier otra información comercial, ya sea escrita, oral o en cualquier otra forma.

## 3. Obligaciones de la Parte Receptora
La Parte Receptora se compromete a:
- Mantener toda la Información Confidencial en estricta reserva.
- No divulgar la Información Confidencial a ningún tercero sin el consentimiento previo y por escrito de la Parte Reveladora.
- Utilizar la Información Confidencial únicamente para evaluar la Transacción.
- Limitar el acceso a la Información Confidencial a empleados o asesores que tengan necesidad de conocerla y estén sujetos a obligaciones similares.

## 4. Vigencia
Este Acuerdo permanecerá vigente por **dos (2) años** a partir de la fecha de suscripción.

## 5. Exclusiones
Este Acuerdo no aplica a información que:
- Ya era de dominio público al momento de la divulgación.
- Pase a ser de dominio público sin culpa de la Parte Receptora.
- Haya sido desarrollada de forma independiente por la Parte Receptora sin uso de la Información Confidencial.

## 6. Devolución de Información
A solicitud o al terminar las conversaciones, la Parte Receptora deberá devolver o destruir toda la Información Confidencial y sus copias.

## 7. Sin Licencia
Nada en este Acuerdo otorga a ninguna de las partes derechos sobre la Información Confidencial de la otra parte, salvo lo expresamente establecido.

## 8. Ley Aplicable
Este Acuerdo se regirá e interpretará de conformidad con las leyes de {governing_law}.

## 9. Acuerdo Completo
Este Acuerdo constituye el entendimiento completo entre las partes sobre el objeto del mismo.

---

**PARTE REVELADORA (VENDEDOR)**

Firma: _______________________________ Fecha: ___________
Nombre: {seller_name}


**PARTE RECEPTORA (COMPRADOR)**

Firma: _______________________________ Fecha: ___________
Nombre: {buyer_placeholder}
"""

    full_nda = nda_en
    if colombia:
        full_nda += nda_es

    import os
    safe_buyer = buyer_placeholder.replace(' ', '_').replace('[', '').replace(']', '')
    if not os.path.exists('.tmp'):
        os.makedirs('.tmp')
    nda_path = f'.tmp/nda_{safe_buyer}.md'
    with open(nda_path, 'w') as f:
        f.write(full_nda)

    output = {
        "Language": "Bilingual (EN/ES)" if colombia else "English",
        "Governing_Law": governing_law,
        "Saved_To": nda_path,
        "NDA_Markdown": full_nda
    }

    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a Mutual NDA for Restaurant M&A")
    parser.add_argument('--seller_name', type=str, required=True)
    parser.add_argument('--restaurant_name', type=str, required=True)
    parser.add_argument('--buyer_name', type=str, default="[Prospective Buyer Full Legal Name]")
    parser.add_argument('--city', type=str, required=True)

    def str2bool(v):
        if isinstance(v, bool):
            return v
        if v.lower() in ('yes', 'true', 't', 'y', '1'):
            return True
        elif v.lower() in ('no', 'false', 'f', 'n', '0'):
            return False
        else:
            raise argparse.ArgumentTypeError('Boolean value expected.')

    parser.add_argument('--colombia', type=str2bool, default=False,
                        help="Generate bilingual EN/ES NDA with Colombian law")

    args = parser.parse_args()

    result = generate_nda(
        args.seller_name,
        args.restaurant_name,
        args.buyer_name,
        args.city,
        args.colombia
    )

    print(json.dumps(result, indent=2))
