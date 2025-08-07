← [上一页: StartOta](ZigBee-StartOta) | [下一页: Native](ZigBee-Native)

---

### UpgradeModuleFW

升级智慧中心ZigBee模块固件版本。

其参数如下：

- **bin**: 提供ZigBee模块的固件的内容，其内容为固件的原始内容的Base64编码
- **url**: 指明ZigBee模块的固件的URL地址

#### 提示：

bin与url参数必须提供一个，若提供了bin则优先采用bin提供的固件内容，否则将依据url指明的地址下载固件内容。

升级命令下发指令如下：

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "UpgradeModuleFW",
  "actargs": "{\"url\": \"http://www.ilifesmart.com/upgrade/LSZG01AGT/LSZG01AGTv0.1.0.6.bin\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```


---

← [上一页: StartOta](ZigBee-StartOta) | [下一页: Native](ZigBee-Native)

[📋 返回目录](Home)