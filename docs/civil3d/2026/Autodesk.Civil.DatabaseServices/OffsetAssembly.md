Specify a controlling offset within an assembly.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesOffsetAssembly\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class OffsetAssembly : IDisposable
```

#### VB

```
Public NotInheritable Class OffsetAssembly
	Implements IDisposable
```

#### C++

```
public ref class OffsetAssembly sealed : IDisposable
```

The OffsetAssembly type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AssemblyId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aedfabfb-1964-fac5-c70f-40c28385e0bb.htm) | Gets the ObjectId of main Assembly. |
|  | [Groups](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0197f80-2676-fc5f-846e-ba8863ab7cd7.htm) | Gets the collection of offset assembly group. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9910446f-2cd4-43ba-3dae-da416117e2eb.htm) | Gets or sets the name of OffsetAssembly. |
|  | [Offset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/65a42e62-ed00-8848-7085-d6ae4b87e874.htm) | Gets or sets the offset from main Assembly. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddSubassembly(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ded0d09-cb76-d4df-ca04-8b86122a881e.htm) | Adds a subassembly to the offset assembly. |
|  | [AddSubassembly(ObjectId, Point)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d951a81-7b81-7861-ff46-c5e9348fd6b8.htm) | Adds a subassembly to the offset assembly and hooks to the specified point of a subassembly. |
|  | [CopySubassembly(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/abdc460a-4c2a-484a-702a-6bf6d5ad93c8.htm) | Copies a subassembly to the offset assembly. |
|  | [CopySubassembly(ObjectId, Point)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e421263a-11e2-559f-6ad8-c8fb4a6262e4.htm) | Copies a subassembly to the offset assembly and hooks to the specified point of a subassembly. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d6bda4bf-1c44-4e70-2835-a85ebca98acb.htm) | Releases all resources used by the OffsetAssembly |
|  | [InsertSubassemblyAfter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef512ee7-e0c5-4895-42e2-bc644da770fa.htm) | Inserts an unassigned subassembly after a subassembly in the offset assembly and hooks to the specified point. |
|  | [InsertSubassemblyBefore](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7989b6c2-b380-82f5-bf04-84f3fc9f52af.htm) | Inserts an unassigned subassembly before a subassembly in the offset assembly. |
|  | [MirrorSubassembly(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08f54bc9-f7fc-0d26-0c33-8910999ba6b2.htm) | Mirrors a subassembly to the offset assembly. |
|  | [MirrorSubassembly(ObjectId, Point)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/234ed8b2-1f0b-eef7-0f3a-5ac2be281be7.htm) | Mirrors a subassembly to the offset assembly and hooks to the specified point of a subassembly. |
|  | [ReplaceSubassembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01d70078-3bae-0854-0463-bc6112161db9.htm) | Replaces a subassembly in the assembly with another unassigned subassembly. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
