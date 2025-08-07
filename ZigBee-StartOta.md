← [上一页: SetCommand](ZigBee-SetCommand) | [下一页: UpgradeModuleFW](ZigBee-UpgradeModuleFW)

---

### StartOta

升级同一类别的ZigBee设备的固件版本。

其参数如下：

- **key**: 指明ZigBee设备需要升级到的特定的固件版本key

有关key定义请参考： api.EpMaintOtaFiles 接口描述有关升级状态的查询请参考： api.EpMaintOtaTasks 接口描述

升级命令下发指令如下：   
Request参数示例：

```json
{
  "agt": "AGT",
  "act": "StartOta",
  "actargs": "{\"key\": \"FL01_ZG10370104_00000002\"}"
}
```

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```

注意：该接口现在支持升级特定ZigBee设备的固件版本。

若需要升级特定ZigBee设备，除了提供key参数之外，还需要提供 me参数。并且key的格式必须为"FL01_ZG_IO_INNER_XXXXXXXX" 或者为"
FL01_ZG_IO_OUTER_XXXXXXXX"，XXXXXXX为特定版本数字。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "StartOta",
  "actargs": "{\"key\": \"FL01_ZG_IO_INNER_00100200\", \"me\": \"3700\"}"
}
```


---

← [上一页: SetCommand](ZigBee-SetCommand) | [下一页: UpgradeModuleFW](ZigBee-UpgradeModuleFW)

[📋 返回目录](Home)