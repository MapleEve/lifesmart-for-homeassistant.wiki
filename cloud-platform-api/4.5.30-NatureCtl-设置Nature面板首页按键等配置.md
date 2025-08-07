← [上一页: 4.5.29 EpConfigAgt 设置智慧中心配置](CloudAPI-4.5.29-EpConfigAgt-设置智慧中心配置) | [下一页: 5. 设备属性定义](DeviceSpec-5.-设备属性定义)

---

### 4.5.30 NatureCtl 设置Nature面板首页按键等配置

#### 4.5.30.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                   |
|:--------------------|:-----------------|:---|:-------------------------------------|
| Interface Name      | NatureCtl        |    | 设置Nature面板首页按键、快捷设备界面、更多按键页等配置。      |
| Partial URL         | api.NatureCtl    | Y  |                                      |
| Content Type        | application/json | Y  |                                      |
| HTTP Method         | POST             | Y  |                                      |
| **Request Content** | **system**       |    |                                      |
|                     | &emsp;`ver`      | Y  | 1.0                                  |
|                     | &emsp;`lang`     | Y  | en                                   |
|                     | &emsp;`sign`     | Y  | 签名值                                  |
|                     | &emsp;`userid`   | Y  | User ID                              |
|                     | &emsp;`appkey`   | Y  | appkey                               |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id      |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒         |
|                     | **method**       | Y  | NatureCtl                            |
|                     | **params**       |    |                                      |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                               |
|                     | &emsp;`act`      | Y  | 操作指令，类型为字符串，具体参考4.5.30.2说明           |
|                     | &emsp;`actargs`  | O  | 操作指令参数，为JSON对象的序列化字符串，具体参考4.5.30.2说明 |
|                     | **id**           | Y  | 消息id号                                |

#### 4.5.30.2 act与actargs参数列表

| Function 功能                     | act 操作指令字符串 | actargs 操作指令参数 | Response 返回结果                                                                                                                                                                                                                |
|:--------------------------------|:------------|:---------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 基于云端数据获取当前面板Favs配置（快速从云端缓存数据获取） | QueryFavs   | 空对象            | {FAV_NAME: FAV_VALUE, ...} 返回当前查询agt下的Favs配置。例如："NM_HOME":{"FAV_b3": false,"icon": "","FAV_b2": false,"FAV_pg1": "A3EAxxxxxxxxxxxxxx/me/ep/643a","FAV_b1": false,"FAV_theme": "black","FAV_b4": false} 常用的配置信息具体参考4.5.30.4说明 |

| Function 功能                     | act 操作指令字符串    | actargs 操作指令参数                                                                         | Response 返回结果                                                                                                                                                                                                           |
|:--------------------------------|:---------------|:---------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 基于面板自身数据远程获取当前面板Favs配置（从面板获取数据） | QueryFavsOnAgt | 空对象，不需要提供参数，可以为null或空对象                                                                | {FAV_ID: {FAV_NAME : FAV_VALUE, ...}, ...} 返回当前查询agt下的Favs配置。例如：{"NM_HOME":{"FAV_b3": false,"icon":"","FAV_b2": false,"FAV_pg1": "A3EAxxxxxxxxxxxxxx/me/ep/643a","FAV_b4": false}} 常用的配置信息具体参考4.5.30.4说明。注意：实际以查询的数据为准。 |
| 设置当前面板Favs配置                    | SetFavs        | {favId, items : {FAV_NAME : FAV_VALUE, ...}} 配置，由name:value键值对组成，常用的配置信息具体参考4.5.30.4说明 | "success"                                                                                                                                                                                                               |

#### 4.5.30.3 范例 - SetFavs

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.NatureCtl`

##### 请求信息：

```json
{
  "id": 974,
  "method": "NatureCtl",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1659345834,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "act": "setFavs",
    "actargs": "{\"favId\": \"NM_HOME\", \"items\": {\"FAV_b3\": \"A3EAxxxxxxxxxxxxxxxx/me/ep/6431\", \"FAV_b2\": \"NULL\", \"FAV_theme\": \"black\"}}"
  }
}
```

##### 签名原始字符串：

```
method:NatureCtl, act:SetFavs, actargs:{"favId":"NM_HOME", "items":{"FAV_b3":"A3EAxxxxxxxxxxxxxxxx/me/ep/6431", "FAV_b2":"NULL", "FAV_theme":"black"}},agt:AGT_xxxxxxxx, time:1659345834, userid:1111111, usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

#### 4.5.30.4 Nature面板Favld设置说明

本表格描述了NatureMINI系列设备通过FavId定义面板的主题、快捷按键等信息。  
查询中若获取的Fav_Name，若未在本表格中提及，则可以先忽略对应的配置。

| FavId   | Fav_Name                   | Fav_Value                                                                                                                                                                                                                           |
|:--------|:---------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| NM_HOME | FAV_b1 FAVb2 FAV_b3 FAV_b4 | 面板首页的4个位置的配置；<br/>Fav Value查询: 值为false时，表示显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明<br/>Fav Value设置: 值为"NULL"时，表示清空对应配置，显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明 |
|         | FAV_pg1 FAV_Pg2            | 面板快捷页面的配置：<br/>Fav Value查询: 值为false时，表示显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"<br/>Fav Value设置: 值为"NULL"时，表示清空对应配置，显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明                   |
|         | FAV_pg2_enable             | 面板快捷页面是否启用FAV_Pg2，默认不启用；<br/>值为false时表示不启用；<br/>值为true时表示启用FAV_Pg2配置；                                                                                                                                                               |
|         | FAV_theme                  | 面板主题设置，默认为系统默认主题；<br/>当前支持的主题值有：<br/>"light"：白昼主题<br/>"black"：暗夜主题<br/>"moon"：红月主题<br/>"cartoon"：卡通主题<br/>设置为"NULL"，表示清空该配置，默认为系统默认主题；                                                                                              |

| FavId     | Fav_Name                          | Fav_Value                                                                                                                                                                                                                                  |
|:----------|:----------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|           | FAV_colox_enable                  | 是否使能面板UI自定义。false表示不使能；true表示使能。                                                                                                                                                                                                           |
|           | FAV_cart_ss                       | 屏保页自定义UI，值为cart key                                                                                                                                                                                                                        |
|           | FAV_cart_home                     | Home首页自定义UI，值为Cart key                                                                                                                                                                                                                     |
|           | FAV_cart_scene                    | 面板首页侧滑第一屏自定义UI，值为cart key                                                                                                                                                                                                                  |
|           | FAV_cart_scene2                   | 面板首页侧滑第二屏自定义UI，值为cart key                                                                                                                                                                                                                  |
| NM_SCENE  | FAV_b1 FAVb2 FAVb3 FAV_b4 FAV_b5  | 面板首页侧滑第一屏6个快捷按键页对应的配置；<br/>Fav_Value查询：值为false时，表示显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明<br/>Fav_Value设置：值为"NULL"时，表示清空对应配置，显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明 |
|           | FAV_enable                        | 是否启用NM_SCENE，默认启用；<br/>值为false时表示不启用；<br/>值为true时表示启用NM_SCENE配置；                                                                                                                                                                           |
|           | FAV_b1 FAV_b2 FAV_b3 FAV_b4 FAVb5 | 面板首页侧滑第二屏6个快捷按键页对应的配置；<br/>Fav_Value查询: 值为false时，表示显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明                                                                                                              |
| NM_SCENE2 | FAV_b6                            | Fav Value设置: 值为"NULL"时，表示清空对应配置，显示空位；值为对象ID时，表示显示对应的对象，形如："A3EAxxxxxxxxxxxxxxxx/me/ep/6431"，具体参考4.5.29.5说明<br/>是否启用NM_SCENE2，默认不启用；                                                                                                        |
|           | FAV_enable                        | 值为false时表示不启用；<br/>值为true时表示启用NM_SCENE2配置；<br/>设置为"NULL"，表示清空该配置；                                                                                                                                                                          |

#### 4.5.30.5 设备或AI对象ID说明

面板上可以配置的对象类型一般有EP设备、IO设备和AI设备；  
若面板作为智慧中心，则可以将面板下的设备和智能配置到首页上进行控制；  
若面板配置了Wi-Fi，则可以通过本地搜索发现同一个网络下其他智慧中心，将同一网络的智慧中心下的设备和智能配置到首页上进行着控制；  
若配置的对象ID信息不存在或错误，面板界面上有可能显示“未知设备"或其他错误。

##### EP设备

对象ID规则为："AGT_ID/me/ep/ME_ID"假若需要配置一个窗帘设备：

若窗帘的信息为:   
agt = "A3EAxxxxxxxxxxxxxxxx"，me = "2202"   
则对象ID配置为：   
"A3EAxxxxxxxxxxxxxxxx/me/ep/2202"

##### IO设备

对象ID规则为："AGT_ID/me/ep/ME_ID/m/IO_IDX"假若需要配置一个面板的第三路开关：

若开关的信息为：  
agt="A3EAxxxxxxxxxxxxxxxx", me="0001", idx="P3"  
则对象ID配置为：  
"A3EAxxxxxxxxxxxxxxxx/me/ep/0001/m/P3"

##### AI设备

对象ID规则为："AGT_ID/me/ai/Al_ID"假若需要配置一个同络下某智慧中心下的场景A:

若场景的信息为:  
agt="A3EAxxxxxxxxxxxxxxxx"，me="4802"，ai="AI_0I_1646821884"  
则对象ID配置为:  
"A3EAxxxxxxxxxxxxxxxx/me/ai/AI_OI_1646821884"


---

← [上一页: 4.5.29 EpConfigAgt 设置智慧中心配置](CloudAPI-4.5.29-EpConfigAgt-设置智慧中心配置) | [下一页: 5. 设备属性定义](DeviceSpec-5.-设备属性定义)

[📋 返回目录](Home)