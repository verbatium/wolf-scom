#pragma once

// Jura coffee machine poller (Impressa J6 tested), ported from an ESPHome custom_component.
// cmd2jura() and update() bodies are unchanged from the original; only the class wiring changed.
// Arduino framework only (uses String, bitRead/bitWrite).

#include <Arduino.h>
#include "esphome/core/component.h"
#include "esphome/components/uart/uart.h"
#include "esphome/components/sensor/sensor.h"
#include "esphome/components/text_sensor/text_sensor.h"

namespace esphome {
namespace jura_coffee {

class JuraCoffee : public PollingComponent, public uart::UARTDevice {
 sensor::Sensor *xsensor1 {nullptr};
 sensor::Sensor *xsensor2 {nullptr};
 sensor::Sensor *xsensor3 {nullptr};
 sensor::Sensor *xsensor4 {nullptr};
 sensor::Sensor *xsensor5 {nullptr};
 text_sensor::TextSensor *xsensor6 {nullptr};
 text_sensor::TextSensor *xsensor7 {nullptr};

 public:
  void set_single_espresso(sensor::Sensor *s) { xsensor1 = s; }
  void set_double_espresso(sensor::Sensor *s) { xsensor2 = s; }
  void set_coffee(sensor::Sensor *s) { xsensor3 = s; }
  void set_double_coffee(sensor::Sensor *s) { xsensor4 = s; }
  void set_cleanings(sensor::Sensor *s) { xsensor5 = s; }
  void set_tray_status(text_sensor::TextSensor *s) { xsensor6 = s; }
  void set_tank_status(text_sensor::TextSensor *s) { xsensor7 = s; }

  long num_single_espresso, num_double_espresso, num_coffee, num_double_coffee, num_clean;
  std::string tray_status, tank_status;

  // Jura communication function taken in entirety from cmd2jura.ino, found at https://github.com/hn/jura-coffee-machine
  String cmd2jura(String outbytes);

  // Polling interval comes from update_interval in YAML (default 60s, as before).
  void update() override;
};

}  // namespace jura_coffee
}  // namespace esphome
