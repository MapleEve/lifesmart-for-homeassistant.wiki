← [上一页: 1.前言](SPOT-1.前言) | [下一页: 3.LifeSmart遥控器API介绍](3.LifeSmart遥控器API介绍)

---

## 2.LifeSmart超级碗(SPOT)OpenAPI交互流程图

**超级碗 SPOT交互流程：**

```mermaid
sequenceDiagram
    participant Third_APP as Third APP
    participant Server
    participant Station
    participant Spot

    autonumber
    
    note over Third_APP, Server: 阶段一: 获取遥控器基础信息
    Third_APP->>Server: irapi.GetCategory
    Server-->>Third_APP: {"ac","acl","box",...}

    Third_APP->>Server: irapi.GetBrands {category}
    Server-->>Third_APP: {"tcl":2,"飞歌":3,...}

    Third_APP->>Server: irapi.GetRemoteIdxs {category,brand}
    Server-->>Third_APP: {"232.irxs","217.irxs",...}

    alt 方式一: 直接发送按键指令 (服务器处理红外码)

        note right of Third_APP: 注1: 发送普通按键指令
        Third_APP->>Server: irapi.SendKeys(category,brand,idx,keys)
        Server->>Station: 转发指令
        Station->>Spot: 转发指令
        Spot-->>Station: ACK
        Station-->>Server: ACK
        Server-->>Third_APP: ACK

        note right of Third_APP: 注2: 发送空调状态指令
        Third_APP->>Server: irapi.SendACKeys(...,power,mode,temp,wind,swing)
        Server->>Station: 转发指令
        Station->>Spot: 转发指令
        Spot-->>Station: ACK
        Station-->>Server: ACK
        Server-->>Third_APP: ACK
        
    else 方式二: APP获取红外码后自行控制发射

        note right of Third_APP: 注3: 获取普通按键的红外码
        Third_APP->>Server: irapi.GetCodes {category,brand,idx,keys}
        Server-->>Third_APP: {"data":"018B4F...","type":1}
        
        note right of Third_APP: 注4: 获取空调状态的红外码
        Third_APP->>Server: irapi.GetACCodes {...,power,mode,temp,wind,swing}
        Server-->>Third_APP: {"data":"677b89...","type":1}

        note right of Third_APP: 发射获取到的红外码
        Third_APP->>Server: irapi.SendCodes {raw_codes_data}
        Server->>Station: 转发指令
        Station->>Spot: 转发指令
        Spot-->>Station: ACK
        Station-->>Server: ACK
        Server-->>Third_APP: ACK

    end
```

**流程说明：**

* **关于控制方式 (注1 和 注2)**
    * 图中 `注1` 和 `注2` 解释了当第三方应用调用 `SendKeys` (发送普通按键) 或 `SendACKeys` (发送空调状态) 时，服务器(
      Server) backend 可通过**两种不同路径**来控制最终的执行设备“超级碗(Spot)”。
    * **注1**: 表示服务器通过**LifeSmart智慧中心(Station)**对超级碗进行中继控制。
    * **注2**: 表示服务器**直接**对超级碗进行控制，不经过Station。

* **关于红外码获取 (注3 和 注4)**
    * **注3** 和 **注4** 分别是获取“普通按键红外码”和“空调状态红外码”的API。
    * 由于空调遥控器比较特殊，它发送的红外码（俗称“全码”）包含了**当前的所有状态**
      （如温度、模式、风速等），而并非单个按键的功能码，因此在API设计上对这两者做了区分。

**推荐使用方式：**

推荐第三方应用使用SendKeys和SendACKeys，当需要深入定制时，才使用GetCodes、GetACCodes、和SendCodes方法对超级碗进行控制。


---

← [上一页: 1.前言](SPOT-1.前言) | [下一页: 3.LifeSmart遥控器API介绍](3.LifeSmart遥控器API介绍)

[📋 返回目录](Home)