Contains the properties of the drawing's pipe network state.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbRuntimeState>]\
    [Autodesk.Civil.RuntimeRuntimeState](RuntimeState.md)\
      Autodesk.Civil.RuntimePipeNetworkState\
\
\
**Namespace:** [Autodesk.Civil.Runtime](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PipeNetworkState : RuntimeState
```

#### VB

```
Public NotInheritable Class PipeNetworkState
	Inherits RuntimeState
```

#### C++

```
public ref class PipeNetworkState sealed : public RuntimeState
```

The PipeNetworkState type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CurrentMacroName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d0f02ba-3b82-4695-fc04-62f81cd73fb9.htm) | Gets the current macro name.  (Inherited from [RuntimeState](RuntimeState.md)) |
|  | [CurrentMacroProject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/722035e2-1f7b-10f3-96c0-c586ee1f4945.htm) | Gets the current macro project.  (Inherited from [RuntimeState](RuntimeState.md)) |
|  | [CurrentPipeId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b14c90c-457a-64d5-bc96-1f18990ab557.htm) | Gets the ID of the current pipe in the network. |
|  | [CurrentStructureId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7e97692c-ce2f-f976-b17f-4b0599efa69c.htm) | Gets the ID of the current structure in the network. |
|  | [IsBreakingPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3d09f28-c62a-1e01-3eb7-33df3d06b52c.htm) | Gets the state if it's breaking a pipe |
|  | [IsConnectingToStructure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/efb73829-6bb6-e236-7082-160451ba8874.htm) | Gets the state if it's connecting to a structure |
|  | [IsCurrentPartBeingAdd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae2452c3-8190-9f5d-ab86-6e58507bf6ce.htm) | Gets the state if the current part is being added. |
|  | [IsInLayoutMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/53dc0bb6-329f-8dfa-284c-a91bc67af61f.htm) | Returns whether the pipe network is in layout mode. |
|  | [IsLayoutUpStream](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/beb974ea-f689-6a58-5064-b4dc578eecb4.htm) | Gets the state if 'upstream' is the current layout flow direction |
|  | [LastPipeElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5734df37-6bd2-a797-45b6-0f94baf863d1.htm) | Gets or sets the elevation of the last pipe in the network. |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b5c04f3-0575-8bfa-364b-9584873e8a7c.htm) | Gets a collection of parameters with boolean values associated with the network state. |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b86f398-2cd6-467f-ec38-ad91fb170c72.htm) | Gets a collection of parameters with double values associated with the network state. |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9efbe8f0-8a93-9ba7-414b-cbc25d996352.htm) | Gets a collection of parameters with long values associated with the network state. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [RuleResourceString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7b61a81a-5c2b-751f-6bcc-fefbb4fe7695.htm) | Resolves resource string ids defined inside the C3DPipeRules.DVB project. |
|  | [SetAlignmentOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/55312cfd-12c0-e484-0db1-ce518f337bde.htm) | Sets the specified parameter of alignment on the current part. |
|  | [SetBoolOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ad0f2cf7-6839-f935-9721-5a286863ab61.htm) | Sets the specified parameter of bool on the current part. |
|  | [SetDoubleOnCurrentPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd3c1866-3eef-ac80-3fde-8d34ecfe76ba.htm) | Sets an double value on the current part for the specified parameter. |
|  | [SetErrorMsgOnCurrentPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc27826d-d840-8318-6f01-49522d48a544.htm) | Sets an error message on the current part for the specified parameter. |
|  | [SetLongOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3a26461a-4378-b902-22e8-16b2236c3a3f.htm) | Sets the specified parameter of long on the current part. |
|  | [SetPointOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3372cb88-935e-3a0d-fd2c-3a2bd3916727.htm) | Sets the specified parameter of point on the current part. |
|  | [SetProfileOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dd9441a3-f093-022d-4081-e9e689f01926.htm) | Sets the specified parameter of profile on the current part. |
|  | [SetStringOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/492f6e39-5187-4c1b-265f-96f91bb39260.htm) | Sets the specified parameter of string on the current part. |
|  | [SetSurfaceOnPart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b3921ba8-f912-ca5f-2deb-fa1626ecfc11.htm) | Sets the specified parameter of surface on the current part. |

## See Also

#### Reference

[Autodesk.Civil.Runtime Namespace](_index.md)
