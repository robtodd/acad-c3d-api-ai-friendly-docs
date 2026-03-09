Roadway Point object. Represents a single point within a subassembly.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]\
    Autodesk.Civil.DatabaseServicesPoint\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Point : [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IPoint
```

#### VB

```
Public NotInheritable Class Point
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]
	Implements IPoint
```

#### C++

```
public ref class Point sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IPoint
```

The Point type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Codes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6fcd8e9-88b1-92fc-176c-f6f9c2785336.htm) | Gets the collection of codes associated with this point. |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15aaf6e8-e10f-d160-4b29-6e7d50f44e21.htm) |  |
|  | [Index](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ede039a3-5794-f079-225c-3c5758d4b9be.htm) |  |
|  | [IsHidden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/670fdf84-fc49-68cf-ef32-6f1109440cdf.htm) | Gets or sets the boolean value that specifies if the Point will be drawn. |
|  | [IsLoopPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed813165-f9b1-f439-4e8a-53624eb9eb9e.htm) | Gets or sets the Point as a loop point for subsequent subassemblies to attach to. |
|  | [Offset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19efb455-ed98-606e-3185-b310451ec23e.htm) |  |
|  | [Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6e2a149b-c757-bab7-87a5-2e4949d65763.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetXYZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b143a200-24a2-f386-062e-bc1c3ca84082.htm) | Gets the XYZ world coordinates from the soe cordinates |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
