← [上一页: elog场景定义举例:](CloudAPI-elog场景定义举例) | [下一页: 撤防状态下,有安防设备事件产生](DeviceSpec-撤防状态下有安防设备事件产生)

---

# 布防状态下,有安防设备事件产生

elog字段定义:

- cgy="alm",
- cls=触发事件的设备IO属性,例如"TR","A","M", lv=3,
- info="0",
- obj = 设备ID,格式为"\${AGT}/me/ep/\${ME_ID}", lc = 防区ID,格式为"\${AGT}/me/lc"或"\${AGT}/me/lc/sub/\${area_id}"
  ,没有防区则为""

示例：

```json
{
  "userid": "7722454",
  "agt": "A3QAAABmAFAGRzczXXXXXX",
  "idx": "s",
  "devtype": "elog",
  "ts": 1675662554000,
  "elog": {
    "cgy": "alm",
    "cls": "TR",
    "lv": 3,
    "info": "0",
    "obj": "A3QAAABmAFAGRzczXXXXXX/me/ep/2722",
    "lc": "A3QAAABmAFAGRzczXXXXXX/me/lc"
  }
}
```


---

← [上一页: elog场景定义举例:](CloudAPI-elog场景定义举例) | [下一页: 撤防状态下,有安防设备事件产生](DeviceSpec-撤防状态下有安防设备事件产生)

[📋 返回目录](Home)