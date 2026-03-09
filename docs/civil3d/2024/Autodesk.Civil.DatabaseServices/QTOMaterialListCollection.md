This class defines the collection of QTO material lists of sample line group.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesQTOMaterialListCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class QTOMaterialListCollection : IEnumerable<QTOMaterialList>
```

#### VB

```
Public NotInheritable Class QTOMaterialListCollection
	Implements IEnumerable(Of QTOMaterialList)
```

#### C++

```
public ref class QTOMaterialListCollection sealed : IEnumerable<QTOMaterialList^>
```

The QTOMaterialListCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3074ba19-a895-1475-52b9-d5c7f32a8264.htm) | Gets the count of material lists in the collection. |
|  | [ItemGuid](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f12b5c23-8b59-918a-209e-f266b1dfeacf.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6b1b96fa-06b6-6cbf-96a9-a129c7454bc1.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/69f692ea-9f07-1e25-5d8f-0e58fc7134bc.htm) |  |
|  | [VolumeCalculationMethodType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d0905678-2130-4936-548d-c2338a4291c0.htm) | Gets or sets the volume calculation method type. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c30782c3-dd67-1e1e-356e-c7bd3bda0f18.htm) | Add an empty material list with the specified name. |
|  | [Fix](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/498ef154-3ad1-3ee9-b615-b6bac0f93fa8.htm) | Fixes material lists for the specified volume calculation method. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e175f91d-4046-65dc-1868-d61870200de2.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/15e424a5-e4e4-a56c-5915-e9aa7af2a7ae.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [ImportCriteria](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ae4b8042-5163-ad30-d4f4-088a211d14b4.htm) | Imports a new QTOMaterialList based on a QuantityTakeoffCriteria. |
|  | [Remove(Guid)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d707b541-c667-2cef-0bd1-98c4ad89995f.htm) | Removes a material list specified by GUID from the collection. |
|  | [Remove(QTOMaterialList)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/27e53917-472a-141c-032c-63c2c534c978.htm) | Removes a material list from the collection. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c80a0bc9-7d4e-7cd9-2364-4e3e1dbabe37.htm) | Removes a material list specified by name from the collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d471bff9-1088-852f-32c1-f6ca61ee9a87.htm) | Removes a material list specified by index from the collection. |
|  | [Validate](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5ffbb2bf-72e3-5eaf-d525-12485f39d7bc.htm) | Validates material lists for the specified volume calculation method. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
