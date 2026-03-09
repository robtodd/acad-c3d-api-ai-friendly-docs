Represents the collection of Corridor objects in the drawing.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]\
    Autodesk.Civil.DatabaseServicesCorridorCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CorridorCollection : [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

#### VB

```
Public NotInheritable Class CorridorCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]
	Implements IEnumerable(Of ObjectId)
```

#### C++

```
public ref class CorridorCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

The CorridorCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/110656e3-7628-4960-3b68-0c017a99a6bf.htm) | Gets the number of Corridors in the drawing / collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f733fac2-ec1a-d065-76d7-12730d121f8a.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/23d5bdd8-3ff5-6107-b7f3-a4045aec4763.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/302de2ee-4cab-3cb7-e689-81f98c89bc97.htm) | Creates a new, empty Corridor. |
|  | [Add(String, String, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a6230989-a8dd-4ba7-7068-6b1bc732afb5.htm) | Creates a new Corridor object with given corridor name, baseline name and feature line. |
|  | [Add(String, String, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/38bf8894-896e-8f6d-1709-b4b8a7780eb3.htm) | Creates a new Corridor corridor object. |
|  | [Add(String, String, ObjectId, String, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bbcfa273-4da1-9348-e932-bb49daf0a710.htm) | Creates a new Corridor object with given corridor name, baseline name, feature line, baseline region name and assembly. |
|  | [Add(String, String, ObjectId, ObjectId, String, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9449018e-2ee7-4f09-4551-9ec89874b542.htm) | Creates a new Corridor object. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/974b8388-b7e9-1ef3-f1af-225a54a1e242.htm) | Implements the method declared in the IEnumerable<T> interface. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/637d78bb-c3ea-a348-b9d2-296e51461828.htm) | Implements the method declared in the IEnumerable interface. |
|  | [RebuildAll](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8f5a8d77-2235-2cd8-4d9e-b4e1d8b6f78f.htm) | Rebuild all corridors in the current database. |

## Remarks

Exposed by the [CivilDocument](../Autodesk.Civil.ApplicationServices/CivilDocument.md) class through the
CorridorCollection property, this class provides an interface to create, access, and remove Corridor objects.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

Corridor object
