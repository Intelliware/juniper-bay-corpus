---
title: "Foreign Exchange Conversion Rate and Markup"
id: fx-conversion-markup
division: payments
classification: internal
doc_type: calculation-methodology
owner: "Head of Payments Operations"
version: "2.1"
effective: 2026-06-01
review: 2027-06-01
summary: "How Juniper Bay turns a mid-market rate into the rate a client pays on cards, wires, online currency exchange and commercial conversions, and how markup revenue is measured."
systems: [flux-fx, current, cardinal]
policies: [payments-risk-policy]
refers_to: [fx-conversion-markup-parameters, international-wire-pricing-and-parameters]
related: [fx-conversion-markup-parameters, international-wire-operating-guide, fx-services-product-sheet, credit-card-operating-guide, payments-wires-and-high-value-payments-overview]
---

# Foreign Exchange Conversion Rate and Markup

## Purpose and scope

This methodology sets out how Juniper Bay converts one currency to another for clients of Juniper Bay Payments and the retail and business banks: foreign-currency card purchases, outgoing and incoming international wires, online and branch currency exchange, and conversions inside business cash management. It is used by Payments Operations to configure Flux, by Finance to measure FX revenue and by Compliance to check disclosure. Corporate and institutional spot and forward pricing is a Capital Markets matter and is covered by *FX Forward and Swap Pricing* and the *Foreign Exchange Services* documents.

## Formula

The rate a client receives is the mid-market rate from Flux, moved against the client by a markup. The markup depends on the channel and, for wires, online exchange and commercial conversions, on the size of the transaction.

```text
Step 1  Client buys foreign currency (pays CAD):
        Client rate = Mid x (1 + m)
Step 2  Client sells foreign currency (receives CAD):
        Client rate = Mid x (1 - m)
Step 3  Card purchase billed in CAD:
        CAD billed = Foreign amount x Network rate x (1 + c)
Step 4  Markup revenue (CAD) = CAD equivalent at Mid x m
Step 5  Weekend rate (Saturday and Sunday quotes):
        m_weekend = m + w
```

Rates are quoted as CAD per one unit of foreign currency. The CAD equivalent at mid is the foreign amount multiplied by Mid, and it also selects the amount tier.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Mid | Mid-market rate for the currency pair at the time of the quote | CAD per foreign unit | Flux |
| m | Markup for the channel and amount tier | Percentage of the mid rate | Parameter schedule, loaded in Flux |
| c | Card conversion markup; public at 2.5% above the exchange rate | Percentage | Cardinal |
| Network rate | Wholesale rate applied by the card networks on the processing date | CAD per foreign unit | Cardinal, from the card networks' settlement file |
| w | Weekend widening, applied while the market is closed | Percentage points | Flux |
| Tier | Band of CAD equivalent at mid (retail exchange, commercial) | CAD | Flux |

## Conventions

- **Rate precision:** client rates are held to six decimal places and rounded half up. Amounts are rounded half up to the cent (or the minor unit of the currency).
- **Which rate applies:** online, mobile and branch quotes use the rate shown to the client when the client confirms. A locked quote is honoured until its quote life ends; after that the client is re-quoted. Card purchases use the network rate for the processing date, not the purchase date.
- **Wires:** the rate is disclosed before the client is bound, together with the wire fee, as the Financial Consumer Protection Framework requires. The wire markup and its discount ladder are held in *Outgoing and incoming international wire: Pricing and Risk Parameters*.
- **Refresh:** Flux publishes new mid rates continuously. Each channel holds a rate for a refresh interval before it is replaced, and a stale-rate alert is raised if a channel has not refreshed within twice its interval.
- **Weekends and holidays:** from Friday close to Sunday evening, quotes carry the weekend widening. A currency whose home market is closed is quoted from the last published mid.
- **Same-currency and zero amounts:** no markup is applied when the two currencies are the same, and a zero or negative amount is rejected before quoting.
- **Markup revenue** is recognised on the settlement date in the FX revenue line of Ledgerline, not on the quote date.

## Worked example

Illustrative values, not current parameters. A client buys USD 9,000 online at a mid of 1.3850 CAD per USD, with an illustrative markup of 0.80%.

1. CAD equivalent at mid = 9,000 x 1.3850 = CAD 12,465.00.
2. Client rate = 1.3850 x (1 + 0.0080) = 1.396080.
3. CAD paid = 9,000 x 1.396080 = CAD 12,564.72.
4. Markup revenue = 12,465.00 x 0.0080 = CAD 99.72, which equals 12,564.72 - 12,465.00.

A card purchase of USD 120.00 with a network rate of 1.3842 and the public 2.5% markup is billed at 120.00 x 1.3842 x 1.025 = CAD 170.26, of which CAD 4.15 is markup.

## Parameters

The calibrated values are the markup for each channel and amount tier, the weekend widening, the refresh interval for each channel and the length of a locked quote. Current values are in the *Foreign Exchange Conversion Rate and Markup: Parameter Schedule*. The card markup of 2.5% is public and appears in the product sheets and fee guides.

## Controls and governance

The Head of Payments Operations owns this method. Changes to markups are approved by the Payments Risk Committee on the recommendation of Payments Operations, after review by Finance and Compliance, and are configured in Flux under the Technology Change Management Standard. Each month Finance reconciles markup revenue in Ledgerline to the Flux conversion log, and Payments Operations samples quotes against the mid and the loaded markup. Flux is the only permitted source of client rates; manual rate overrides need a second approver and are logged. Disclosure wording is reviewed by Compliance under the Complaint Handling Policy and the Payments Risk Policy.

## Regulatory basis

Rate and fee disclosure before a client is bound follows the Bank Act and the Financial Consumer Protection Framework administered by the Financial Consumer Agency of Canada. Reporting of international transfers of CAD 10,000 or more follows the Proceeds of Crime (Money Laundering) and Terrorist Financing Act, and the exchange rate used for that threshold is the Bank of Canada rate, not the client rate.

## Related documents

*International wires:* *Outgoing and incoming international wire: Staff Operating Guide*. *Cards:* *Credit card (all personal cards): Staff Operating Guide*. *Products:* *Foreign Exchange Services*. *Policy:* *Payments Risk Policy*. *Systems:* the *Flux System Overview*.
