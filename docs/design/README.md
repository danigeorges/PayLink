# PayLink – Design Diagrams

This folder contains the editable Mermaid source for the Phase 1 design diagrams.

| Diagram | File |
|---|---|
| Use-case diagram | [use-case-diagram.md](./use-case-diagram.md) |
| Domain class diagram | [domain-class-diagram.md](./domain-class-diagram.md) |
| Pay-a-bill sequence | [pay-bill-sequence-diagram.md](./pay-bill-sequence-diagram.md) |
| Refund failed payment sequence | [refund-sequence-diagram.md](./refund-sequence-diagram.md) |
| Payment state diagram | [payment-state-diagram.md](./payment-state-diagram.md) |
| Database ER diagram | [database-er-diagram.md](./database-er-diagram.md) |

## Notes

- Each diagram is stored as Mermaid source inside a `mermaid` code block so GitHub can render it in the Markdown preview.
- The payment flow preserves the distinction between a failed payment and an unknown biller result. An `Unknown` payment must be reconciled; it must not be automatically refunded.
- The domain class diagram represents the conceptual object model. The ER diagram is its proposed relational database mapping; table details should be validated against the final requirements and implementation.
