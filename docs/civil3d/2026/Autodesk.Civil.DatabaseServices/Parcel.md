An object that represents real estate parcels, such as lots in a subdivision, and other features that have closed
boundaries (such as bodies of water and soil regions).

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    Autodesk.Civil.DatabaseServicesParcel\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Parcel : Entity
```

#### VB

```
Public NotInheritable Class Parcel
	Inherits Entity
```

#### C++

```
public ref class Parcel sealed : public Entity
```

The Parcel type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Address](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d45d40b-6ae5-d28f-e067-3fd9a1d8ef7a.htm) | Gets or sets the address of the parcel. It returns empty string if attribute is not set |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AreaLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b01c9ddb-2610-4189-3380-596d7da69589.htm) | Gets or sets the location of the parcel area. |
|  | [AreaSelectionLabelLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8676f22a-3f68-2b15-fa11-a015666aaf9f.htm) | Gets or sets the location of the parcel area selection label. |
|  | [AreaSelectionLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ef09569-5e16-9434-deb5-29dd23cb39fd.htm) | Gets or sets the styleId of the parcel area selection label. |
|  | [Centroid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dbb7b070-d99c-c7bc-8012-b59c1bab0a56.htm) | Gets the centroid of the parcel area. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsAreaSelectionLabelPinned](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4baf8735-ff61-453a-53dc-1904125ff9cf.htm) | Gets or sets the pinned state of the parcel area selection label. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [Number](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d92aeb95-2550-b59e-1c29-32c00eafb522.htm) | Enable user to set the ParcelNumber to the number which is original or not used by other Parcels. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8484e71a-1648-4037-a990-12c6869c5538.htm) | Sets the Parcel's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [TaxId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e4a17088-c1f7-f8c7-68a6-b7cfe1ace482.htm) | Gets or sets the tax id of the parcel. It returns zero if attribute is not set |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [GetAvailableParcelAreaLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/238c9c82-a800-7ba2-bfa0-abd8c9bf67fc.htm) | Gets an ObjectIdCollection of the ParcelAreaLabels in a Parcel. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetUDPValue(UDPBoolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6a3c7a7-ecfd-4f97-cf61-99361c83fb43.htm) | Gets the value the for the user-defined property with a boolean data type. |
|  | [GetUDPValue(UDPDouble)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/def0bef5-4f4f-c0fa-1bd8-46ce02e70037.htm) | Gets the value the for the user-defined property with a double data type. |
|  | [GetUDPValue(UDPEnumeration)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b2742ef-7ad6-ff50-ae55-ddeba2a015a6.htm) | Gets the value the for the user-defined property with an enumeration data type. |
|  | [GetUDPValue(UDPInteger)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4bffa81-fb23-d59a-53e4-b8fa141c1656.htm) | Gets the value the for the user-defined property with an integer data type. |
|  | [GetUDPValue(UDPString)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6e4e4184-86e3-e12d-581a-0f2d9c31d677.htm) | Gets the value the for the user-defined property with a string data type. |
|  | [ResetAreaSelectionLabel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8846171b-3cb2-12f6-7d4f-25946429435c.htm) | Resets the parcel area selection label to its defaults. |
|  | [SetUDPValue(UDPBoolean, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/431d0f1d-9e92-400e-de26-5f2e2605e91c.htm) | Sets the value the for the user-defined property with a boolean data type. |
|  | [SetUDPValue(UDPDouble, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4fa2910-6a92-daae-a48a-a8ffba86c5a1.htm) | Sets the value the for the user-defined property with a double data type. |
|  | [SetUDPValue(UDPEnumeration, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/05beca27-e1a2-f6cc-c8c6-fac7ddba6c99.htm) | Sets the value the for the user-defined property with an enumeration data type. |
|  | [SetUDPValue(UDPInteger, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c0521fac-6a86-41ee-e744-3f4752724e97.htm) | Sets the value the for the user-defined property with an integer data type. |
|  | [SetUDPValue(UDPString, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/daf90ffe-4fdd-af41-be81-b14b0508d44c.htm) | Sets the value the for the user-defined property with a string data type. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
