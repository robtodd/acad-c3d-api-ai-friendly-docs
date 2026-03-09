This class defines the QTO material of sample line group

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesQTOMaterial\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class QTOMaterial : IEnumerable<QTOMaterialItem>,
	IDisposable
```

#### VB

```
Public NotInheritable Class QTOMaterial
	Implements IEnumerable(Of QTOMaterialItem), IDisposable
```

#### C++

```
public ref class QTOMaterial sealed : IEnumerable<QTOMaterialItem^>,
	IDisposable
```

The QTOMaterial type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/05ea45df-dfde-229b-7ce9-2c4f1ebe18cf.htm) | Gets the count of material items. |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f68cde40-1ceb-d8d0-1691-dded1d17f05f.htm) | Gets the GUID. |
|  | [IsSubcriteriaSupported](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/77fb78a8-c62c-b5e6-3085-dd637bfeeba9.htm) | Gets the boolean value indicating whether sub criteria is supported. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/70346ee1-8353-9ccc-e6b2-e6ec103554a2.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/48067874-2786-02b9-52fe-a1d5e5246d34.htm) |  |
|  | [MaterialGaps](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6cde81d7-cf79-1209-2ed3-c8f151da7256.htm) | Gets the collection of material gap. |
|  | [MaterialListGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0a691be9-0652-1c4a-5b8b-d5e0fe7bfe2a.htm) | Gets the GUID of its parent material list. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f631ca50-e4db-697b-983b-9666f2188d45.htm) | Gets or sets the name. |
|  | [QuantityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/982b3b4e-6cf4-7cb8-9bd3-c5d3bc0f8c4e.htm) | Gets or sets the material quantity type. |
|  | [SampleLineGroupId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/90481b7c-42c3-9dc2-b616-4a8afbad798b.htm) | Gets the ObjectId of the sample line group. |
|  | [ShapeStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69a10840-07d0-08e1-984e-32a53ed412f9.htm) | Gets or Sets the ObjectId of the style used to display the material in a section view. |
|  | [Subcriteria](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9ef2a75e-cc4b-8a08-8135-9a22cabde2aa.htm) | Gets all sub criteria in the material. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86ad08ee-d749-cf77-d1ef-080a5a1676e9.htm) | Adds a material item with the sampled surface to the material. |
|  | [Add(ObjectId, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9563383-0951-027c-e8a8-bccff1c24274.htm) | Adds a material item with the sampled corridor shape to the material. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3e39e826-d391-072b-713e-c0b2b88ab05a.htm) | Releases all resources used by the QTOMaterial |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/914c223d-c01e-187a-85f4-d51be873a313.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a73073a-7523-ab0f-c4e2-54649abaafe3.htm) | Gets the factor value. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/45795263-1f4d-61e5-2c3b-0495f9b76741.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [IsFactorApplicable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e4bfe437-b3cc-f941-0f29-003477aee398.htm) | Gets a boolean value indicating whether the specified factor is applicable. |
|  | [Remove(QTOMaterialItem)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/11234c0b-31d3-1468-f212-002deeb3dd4d.htm) | Removes a material item from the material. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6ac252f2-b6e5-a233-9e61-16fc020cbed4.htm) | Removes a material item specified by name from the material. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16aa852c-7cf0-f3f0-aeb3-3dc63a301dc7.htm) | Removes a material item specified by index from the material. |
|  | [SetFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf27d03e-bb55-f171-d193-7252b0548a59.htm) | Sets the factor value. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
