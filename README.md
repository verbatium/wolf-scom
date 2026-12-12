# wolf-scom
Esphome component for monitoring communication between DWT and Gas boiler using SCOM protocol

Protocol notes and a raw bus capture: [docs/scom-protocol.md](docs/scom-protocol.md)

## jura_coffee

Polls a Jura coffee machine (tested with Impressa J6) over its service UART and publishes the counters and
tray / water tank status. Port of the old `custom_component` from
[hn/jura-coffee-machine](https://github.com/hn/jura-coffee-machine) (`cmd2jura`). Arduino framework (ESP8266) only.

Every `update_interval` it sends `RT:0000` (single/double espresso, coffee, double coffee, cleanings) and `IC:`
(bit 4 tray missing, bit 5 fill tank). The target entities are declared elsewhere in the config and referenced by id:

```yaml
external_components:
  - source:
      type: git
      url: https://github.com/verbatium/wolf-scom
      ref: jura
    components: [ jura_coffee ]

uart:
  id: uart_bus
  tx_pin: GPIO5
  rx_pin: GPIO4
  baud_rate: 9600

sensor:
  - platform: template
    id: num_coffee
    name: "Coffees Made"
    accuracy_decimals: 0
    lambda: "return {};"

text_sensor:
  - platform: template
    id: tank_status
    name: "Water Tank Status"
    lambda: "return {};"

jura_coffee:
  uart_id: uart_bus
  update_interval: 60s
  coffee: num_coffee          # all keys optional
  tank_status: tank_status
  # single_espresso, double_espresso, double_coffee, cleanings: sensor ids
  # tray_status: text_sensor id
```

A poll blocks for up to ~5 s per command if the machine does not answer.
