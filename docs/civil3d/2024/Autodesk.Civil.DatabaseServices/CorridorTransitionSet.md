Corridor transition set.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesCorridorTransitionSet\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CorridorTransitionSet : DisposableWrapper
```

#### VB

```
Public NotInheritable Class CorridorTransitionSet
	Inherits DisposableWrapper
```

#### C++

```
public ref class CorridorTransitionSet sealed : public DisposableWrapper
```

The CorridorTransitionSet type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorTransitionSet(String, BaselineRegion, ObjectId, CorridorTransitionNameType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df4c8301-7b2c-b530-0085-c3a5a3b5d95c.htm) | Constructor. |
|  | [CorridorTransitionSet(String, BaselineRegion, String, CorridorTransitionNameType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bdd18217-0aa0-209d-f4f3-b090caba84f5.htm) | Constructor. |
|  | [CorridorTransitionSet(String, BaselineRegion, String, CorridorTransitionNameType, SubassemblySideType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/27c18f75-805d-4f4c-3bb6-201fb735cd38.htm) | Constructor. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Comment](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d50dc987-bc72-3131-8539-4c16c559c66c.htm) | Gets or sets transition set's comment. |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/161b6858-7e34-fcc9-48ee-f9747884baaf.htm) | Gets or sets transition set's name. |
|  | [NameType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a67b585a-eff4-de47-72ab-d7b7b7262c52.htm) | Gets subassembly name type used to find contiguous subassemblies. |
|  | [StationLocked](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f81f2cb-0c2a-4fbe-e145-831caaef562a.htm) | Gets or sets transition set's station lock status. |
|  | [SubassemblyName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/405d8419-d0e6-ee10-0cbe-a260380acef7.htm) | Gets subassembly name used to find contiguous subassemblies. |
|  | [TransitionCount](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5d4d6801-b122-8b28-2bd6-f7f4fd497173.htm) | Gets transition count. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddTransition](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/875a32e7-b333-128c-5913-7d0454681788.htm) | Adds transition to the transition set. |
|  | [AddTransition(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e5fad45b-d3e8-c308-a7e2-11c08d54a940.htm) | Adds transition to the transition set. |
|  | [GetTransitionAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/32004b25-214a-204f-34b0-a9f9af437ea2.htm) | Gets transition at specific index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
