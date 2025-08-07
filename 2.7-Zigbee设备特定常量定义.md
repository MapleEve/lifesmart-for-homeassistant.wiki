← [上一页: 返回数据说明：](ZigBee-返回数据说明) | [下一页: 2.7.1 DoorLock](ZigBee-2.7.1-DoorLock)

---

## 2.7 Zigbee设备特定常量定义

### 2.7.1 DoorLock

#### 2.7.1.1 Operation Event Sources

| Value | Source        |
|:------|:--------------|
| 0x00  | Keypad        |
| 0x01  | RF            |
| 0x02  | Manual        |
| 0x03  | RFID          |
| 0xFF  | Indeterminate |

#### 2.7.1.2 Operation Event Codes

| Value | Operation Event Code              | Keypad | RF | Manual | RFID |
|:------|:----------------------------------|:-------|:---|:-------|:-----|
| 0x00  | UnknownOrMfgSpecific              | A      | A  | A      | A    |
| 0x01  | Lock                              | A      | A  | A      | A    |
| 0x02  | Unlock                            | A      | A  | A      | A    |
| 0x03  | LockFailureInvalidPINorID         | A      | A  |        | A    |
| 0x04  | LockFailureInvalidSchedule        | A      | A  |        | A    |
| 0x05  | UnlockFailureInvalidPINorID       | A      | A  |        | A    |
| 0x06  | UnlockFailureInvalidSchedule      | A      | A  |        | A    |
| 0x07  | OneTouchLock                      |        |    | A      |      |
| 0x08  | KeyLock                           |        |    | A      |      |
| 0x09  | KeyUnlock                         |        |    | A      |      |
| 0x0A  | AutoLock                          |        |    | A      |      |
| 0x0B  | ScheduleLock                      |        |    | A      |      |
| 0x0C  | ScheduleUnlock                    |        |    | A      |      |
| 0x0D  | Manual Lock (Key or Thumbturn)    |        |    | A      |      |
| 0x0E  | Manual Unlock (Key or Thumbturn)  |        |    | A      |      |
| 0x0F  | Non-Access User Operational Event | A      |    |        |      |


---

← [上一页: 返回数据说明：](ZigBee-返回数据说明) | [下一页: 2.7.1 DoorLock](ZigBee-2.7.1-DoorLock)

[📋 返回目录](Home)