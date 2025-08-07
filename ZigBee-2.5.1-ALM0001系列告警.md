← [上一页: 2.5 Zigbee设备特定属性说明](2.5-Zigbee设备特定属性说明) | [下一页: 2.5.2 ALM0009系列告警](ZigBee-2.5.2-ALM0009系列告警)

---

### 2.5.1 ALM0001系列告警

ALM0001系列告警是电池电量类告警，在ZigBee Cluster定义里面，0x0001特指PowerConfiguration。ALM0001系列告警其IO名称的组成为 "
ALM0001+endpoint" ，例如： "ALM00011"，"ALM00012"。

ALM0001系列告警其Value值定义如下：

| 第Bit位 | Description描述                                                                            |
|:------|:-----------------------------------------------------------------------------------------|
| 0     | BatteryVoltageMinThreshold or BatteryPercentageMinThreshold reached for Battery Source 1 |
| 1     | BatteryVoltageThreshold1 or BatteryPercentageThreshold1 reached for Battery Source 1     |
| 2     | BatteryVoltageThreshold2 or BatteryPercentageThreshold2 reached for Battery Source 1     |
| 3     | BatteryVoltageThreshold3 or BatteryPercentageThreshold3 reached for Battery Source 1     |
| 10    | BatteryVoltageMinThreshold or BatteryPercentageMinThreshold reached for Battery Source 2 |
| 11    | BatteryVoltageThreshold1 or BatteryPercentageThreshold1 reached for Battery Source 2     |
| 12    | BatteryVoltageThreshold2 or BatteryPercentageThreshold2 reached for Battery Source 2     |
| 13    | BatteryVoltageThreshold3 or BatteryPercentageThreshold3 reached for Battery Source 2     |
| 20    | BatteryVoltageMinThreshold or BatteryPercentageMinThreshold reached for Battery Source 3 |
| 21    | BatteryVoltageThreshold1 or BatteryPercentageThreshold1 reached for Battery Source 3     |
| 22    | BatteryVoltageThreshold2 or BatteryPercentageThreshold2 reached for Battery Source 3     |
| 23    | BatteryVoltageThreshold3 or BatteryPercentageThreshold3 reached for Battery Source 3     |
| 30    | Mains power supply lost/unavailable (ie, device is running on battery)                   |


---

← [上一页: 2.5 Zigbee设备特定属性说明](2.5-Zigbee设备特定属性说明) | [下一页: 2.5.2 ALM0009系列告警](ZigBee-2.5.2-ALM0009系列告警)

[📋 返回目录](Home)