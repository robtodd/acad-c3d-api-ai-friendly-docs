This class defines the pressure part information used to specify a particular pressure part.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServices.StylesPressurePartSize\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressurePartSize : DisposableWrapper,
	IEquatable<PressurePartSize>
```

#### VB

```
Public NotInheritable Class PressurePartSize
	Inherits DisposableWrapper
	Implements IEquatable(Of PressurePartSize)
```

#### C++

```
public ref class PressurePartSize sealed : public DisposableWrapper,
	IEquatable<PressurePartSize^>
```

The PressurePartSize type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a927202-212b-9e0f-b5a8-20b8a8c858c0.htm) | Gets or sets the description. |
|  | [Domain](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08ac4622-80f0-f3f6-98f5-cc2bd6d88b39.htm) | Gets the domain. |
|  | [FamilyGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/954b2bcc-7d8b-23a7-b82e-f7dc7ae00bbf.htm) | Gets the family guid. |
|  | [IsValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8fe6430f-5b35-3301-4093-fd6f37af3600.htm) | Returns if the part size is available in the catalog |
|  | [PartListId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5b2b8d92-e971-c275-c6b1-8e7099b3777d.htm) | Gets ObjectId of the [PressurePartList](PressurePartList.md) object that owns this part size. |
|  | [PartSizeGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2b424a5-b241-cad4-b146-ad4926c4338f.htm) | Gets the part guid. |
|  | [PartType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed7a7237-532d-9e24-1826-bca6cd32616c.htm) | Gets the type. |
|  | [RenderMaterialId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d7c1ac3-5e65-6891-ffe6-3961eb2482de.htm) | Gets or sets the render material id. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/89a9355c-b24d-9435-49e5-aab74d725620.htm) | Gets or sets the part style id. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Equals(Object)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/46b09219-f9fb-9f53-99bd-4d0287bf3abc.htm) | Checks whether two object equals.  (Overrides DisposableWrapper.Equals(Object)) |
|  | [Equals(PressurePartSize)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9343a541-510e-3f28-47d8-ebc37c8f84a6.htm) | Checks whether two object equals. |
|  | [GetHashCode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc024fb9-c4f3-b3cb-25a7-fd0c97cc6234.htm) | Gets the hash code.  (Overrides DisposableWrapper.GetHashCode) |
|  | [GetProperty](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2696978e-f2ad-41d1-8e3b-0116e6739087.htm) | Gets the specified part property. |
|  | [SetProperty](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16e71abf-1ea5-2dfc-e20a-52f00eaacd0e.htm) | Sets the specified part property. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
